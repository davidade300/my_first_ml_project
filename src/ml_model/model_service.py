import os
from threading import Lock
from typing import Any

import joblib

from ml_model.schemas import PredictionRequest


class SingletonMeta(type):
    _instances: dict[type, Any] = {}
    _lock: Lock = Lock()

    def __call__(cls, *args: Any, **kwargs: Any):
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    cls._instances[cls] = super.__call__(*args, **kwargs)

        return cls._instances[cls]


class ModelService(metaclass=SingletonMeta):
    def __init__(self):
        self._state_lock: Lock = Lock()
        self._model: Any = None

    def load(self, model_path: str | None = None) -> None:
        path: str = model_path or os.environ.get(
            'MODEL_PATH', '/app/models/churn_model.joblib'
        )
        model = joblib.load(path)

        with self._state_lock:
            self._model = model

    def predict(self, customer_data: PredictionRequest): ...
    # TODO: Terminar de implementar isso