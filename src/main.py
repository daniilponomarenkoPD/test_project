import uvicorn
from fastapi import FastAPI

from src.config import settings
from src.router import api_router

if settings.ENVIRONMENT == "DEV":
    app = FastAPI(
        title=settings.APP_NAME,
        debug=True,
        summary="",
        version="0.1.0",
        # contact={
        #     "name": "",
        #     "url": "",
        #     "email": "",
        # },
        openapi_tags=[
            {"name": "auth", "description": "Authentication"},
        ],
        separate_input_output_schemas=True,
        swagger_ui_parameters={
            "defaultModelsExpandDepth": -1,
            "syntaxHighlight.theme": "arta",
            "displayRequestDuration": True,
            "filter": True
        },
    )


app.include_router(api_router)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=settings.APP_PORT)
