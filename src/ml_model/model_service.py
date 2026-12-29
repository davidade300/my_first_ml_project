import os
from typing import Any, Literal

import joblib
import pandas as pd

from ml_model.schemas import PredictionRequest, PredictionResponse


class ModelService:
    def __init__(self):
        self._model: Any = None

    def load(self, model_path: str | None = None) -> None:
        path: str = model_path or os.environ.get(
            'MODEL_PATH', '/app/models/churn_classifier.joblib'
        )

        model = joblib.load(path)
        self._model = model

    def predict(self, customer_data: PredictionRequest) -> PredictionResponse:

        if self._model is None:
            raise RuntimeError('Modelo não carregado, verificar lifespan')

        df = pd.DataFrame([customer_data.model_dump(by_alias=True)])
        pred: Literal['Yes', 'No'] = (
            'Yes' if int(self._model.predict(df)[0]) == 1 else 'No'
        )
        prob = self._model.predict_proba(df)[0, 1]

        return PredictionResponse(prediction=pred, probability=prob)
