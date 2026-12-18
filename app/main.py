
import time
import logging
import csv
import io
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel

from app.metrics import record_success, record_failure, get_metrics
from app.engine import process_order
from app.database import (
    create_table,
    save_order,
    get_all_orders,
    get_category_summary,
    get_warehouse_summary
)

# Initialize application
app = FastAPI(title="Business Automation System")

# Resolve frontend files relative to this file
BASE_DIR = Path(__file__).resolve().parent
INDEX_FILE = BASE_DIR / "index.html"
DASHBOARD_FILE = BASE_DIR / "dashboard.html"

# Configure logging
logging.basicConfig(
    filename="business_automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# Initialize database
create_table()


class Order(BaseModel):
    product: str
    category: str
    quantity: int
    unit_price: float


# Health check
@app.get("/health")
def health():
    return {"status": "healthy"}


# Debug endpoint
@app.get("/debug")
def debug():
    return {
        "app_name": app.title,
        "registered_routes": [
            route.path for route in app.routes
        ]
    }


# Homepage
@app.get("/")
def home():
    return FileResponse(INDEX_FILE)


# Order form
@app.get("/form")
def order_form():
    return FileResponse(INDEX_FILE)


# Analytics dashboard
@app.get("/dashboard")
def dashboard():
    return FileResponse(DASHBOARD_FILE)


# Create and process an order
@app.post("/orders")
def create_order(order: Order):
    start_time = time.perf_counter()

    try:
        order_data = order.model_dump()

        # Apply business rules
        processed_order = process_order(order_data)

        # Save processed order
        order_id = save_order(processed_order)

        record_success(start_time)

        logger.info(
            "Order %s processed successfully: %s",
            order_id,
            processed_order["product"]
        )

        return {
            "message": "Order processed successfully",
            "order_id": order_id,
            "processed_order": processed_order
        }

    except ValueError as error:
        record_failure()
        logger.warning("Order processing failed: %s", error)

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# Performance metrics
@app.get("/metrics")
def performance_metrics():
    return get_metrics()


# Retrieve all orders
@app.get("/orders")
def get_orders():
    return get_all_orders()


# Category analytics
@app.get("/analytics/categories")
def category_analytics():
    return get_category_summary()


# Warehouse analytics
@app.get("/analytics/warehouses")
def warehouse_analytics():
    return get_warehouse_summary()


# Export orders to CSV
@app.get("/export/orders")
def export_orders():
    orders = get_all_orders()

    if not orders:
        raise HTTPException(
            status_code=404,
            detail="No orders available to export"
        )

    output = io.StringIO()

    writer = csv.DictWriter(
        output,
        fieldnames=orders[0].keys()
    )

    writer.writeheader()
    writer.writerows(orders)

    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=orders_report.csv"
        }
    )


# Export category analytics to CSV
@app.get("/export/categories")
def export_categories():
    data = get_category_summary()

    if not data:
        raise HTTPException(
            status_code=404,
            detail="No category data available"
        )

    output = io.StringIO()

    writer = csv.DictWriter(
        output,
        fieldnames=data[0].keys()
    )

    writer.writeheader()
    writer.writerows(data)

    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=category_report.csv"
        }
    )


# Export warehouse analytics to CSV
@app.get("/export/warehouses")
def export_warehouses():
    data = get_warehouse_summary()

    if not data:
        raise HTTPException(
            status_code=404,
            detail="No warehouse data available"
        )

    output = io.StringIO()

    writer = csv.DictWriter(
        output,
        fieldnames=data[0].keys()
    )

    writer.writeheader()
    writer.writerows(data)

    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=warehouse_report.csv"
        }
    )
