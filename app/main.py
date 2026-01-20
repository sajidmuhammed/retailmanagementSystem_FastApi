from fastapi import FastAPI
from app.api.v1.routers import auth, products, inventory, sales, analytics
from app.core.logging_config import setup_logging
from app.core.exception import http_exception_handler, generic_exception_handler
from fastapi.exceptions import HTTPException
from app.core.middleware import RequestLoggingMiddleware

app = FastAPI(
    title="Retail Analytics Platform",
    description="API for managing products, inventory, sales, and analytics in retail businesses.",
    version="1.0.0",
    docs_url="/swagger",
    redoc_url="/redoc",
    openapi_url="/api/v1/openapi.json",
    contact={
        "name": "Sajid",
        "email": "muhammedsajid369@gmail.com",
    },
    license_info={
        "name": "MIT",
    },
    swagger_ui_parameters={"syntaxHighlight.theme": "obsidian"}
)

# Setup logging first
setup_logging()

# Add middleware for request logging
app.add_middleware(RequestLoggingMiddleware)

# Global exception handlers
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

# routers
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(inventory.router)
app.include_router(sales.router)
app.include_router(analytics.router)
