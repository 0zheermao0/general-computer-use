from fastapi import APIRouter

from .routes import health, personas, runtime, knowledge

api_router = APIRouter()
api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(personas.router, prefix="/personas", tags=["personas"])
api_router.include_router(runtime.router, prefix="/runtime", tags=["runtime"])
api_router.include_router(knowledge.router, prefix="/knowledge", tags=["knowledge"])
