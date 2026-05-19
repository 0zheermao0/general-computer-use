from fastapi import FastAPI

from .api.router import api_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Universal GUI Agent",
        version="0.1.0",
        description="Control plane for persona-driven GUI automation.",
    )
    app.include_router(api_router, prefix="/api")
    return app


app = create_app()
