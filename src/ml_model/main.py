import asyncio
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.responses import JSONResponse
from starlette.status import HTTP_200_OK

from ml_model.model_service import ModelService
from ml_model.schemas import PredictionRequest, PredictionResponse


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    service = ModelService()
    await asyncio.to_thread(service.load)
    app.state.model_service = service
    try:
        yield
    finally:
        app.state.model_service = None


app = FastAPI(lifespan=lifespan)


@app.get('/hello')
async def hello() -> JSONResponse:
    return JSONResponse(content={'hello': 'world'}, status_code=HTTP_200_OK)


@app.post('/predict')
async def predict(prediction_request: PredictionRequest) -> PredictionResponse:
    service: ModelService = app.state.model_service
    prediction: PredictionResponse = await asyncio.to_thread(
        service.predict, prediction_request
    )
    return prediction
