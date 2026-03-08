"""EduNation Academy FastAPI application entrypoint."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.utils.logging import setup_logging
from app.utils.exceptions import AppException
from app.api.routes import (
    auth,
    users,
    groups,
    enrollments,
    awards,
    wallet,
    products,
    orders,
    reviews,
    leaderboards,
    policies,
    audit,
    system,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events."""
    setup_logging()
    yield
    # Shutdown cleanup if needed


settings = get_settings()

app = FastAPI(
    title="EduNation Academy API",
    description="Gamified educational platform for learning centers",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=settings.cors_credentials,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(AppException)
async def app_exception_handler(request, exc: AppException):
    """Handle custom app exceptions with consistent format."""
    from fastapi.responses import JSONResponse
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": exc.message,
            "error": exc.detail,
        },
    )


app.include_router(auth.router, prefix=f"{settings.api_v1_prefix}/auth", tags=["Auth"])
app.include_router(users.router, prefix=f"{settings.api_v1_prefix}/users", tags=["Users"])
app.include_router(groups.router, prefix=f"{settings.api_v1_prefix}/groups", tags=["Groups"])
app.include_router(enrollments.router, prefix=f"{settings.api_v1_prefix}/enrollments", tags=["Enrollments"])
app.include_router(awards.router, prefix=f"{settings.api_v1_prefix}/awards", tags=["Awards"])
app.include_router(wallet.router, prefix=f"{settings.api_v1_prefix}/wallet", tags=["Wallet"])
app.include_router(products.router, prefix=f"{settings.api_v1_prefix}/products", tags=["Products"])
app.include_router(orders.router, prefix=f"{settings.api_v1_prefix}/orders", tags=["Orders"])
app.include_router(reviews.router, prefix=f"{settings.api_v1_prefix}/reviews", tags=["Reviews"])
app.include_router(leaderboards.router, prefix=f"{settings.api_v1_prefix}/leaderboards", tags=["Leaderboards"])
app.include_router(policies.router, prefix=f"{settings.api_v1_prefix}/policies", tags=["Policies"])
app.include_router(audit.router, prefix=f"{settings.api_v1_prefix}/audit", tags=["Audit"])
app.include_router(system.router, prefix="/api", tags=["System"])
