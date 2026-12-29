from typing import Any, Literal

from pydantic import BaseModel, Field, field_validator


class PredictionRequest(BaseModel):
    gender: Literal['Male', 'Female'] = Field(
        description='Gênero do cliente', alias='gender'
    )
    senior_citizen: Literal[0, 1] = Field(
        description='Se o cliente é idoso(1) ou não(0)', alias='SeniorCitizen'
    )
    partner: Literal['Yes', 'No'] = Field(
        description='Se o cliente tem parceiro(a)', alias='Partner'
    )
    dependents: Literal['Yes', 'No'] = Field(
        description='Se o cliente tem dependentes', alias='Dependents'
    )
    tenure: int = Field(
        description='Tempo de contrato do cliente em meses', alias='tenure'
    )
    phone_service: Literal['Yes', 'No'] = Field(
        description='Se o cliente tem serviço de telefone',
        alias='PhoneService',
    )
    multiple_lines: Literal['No phone service', 'No', 'Yes'] = Field(
        description='Se o cliente tem múltiplas linhas de telefone ou internet',
        alias='MultipleLines',
    )
    internet_service: Literal['DSL', 'Fiber optic', 'No'] = Field(
        description='Se o cliente tem serviço de internet',
        alias='InternetService',
    )

    Online_security: Literal['No', 'Yes', 'No internet service'] = Field(
        description='Se o cliente tem segurança online', alias='OnlineSecurity'
    )
    Online_backup: Literal['No', 'Yes', 'No internet service'] = Field(
        description='Se o cliente tem backup online', alias='OnlineBackup'
    )
    Device_protection: Literal['No', 'Yes', 'No internet service'] = Field(
        description='Se o cliente tem proteção de dispositivo',
        alias='DeviceProtection',
    )
    Tech_support: Literal['No', 'Yes', 'No internet service'] = Field(
        description='Se o cliente possui suporte técnico', alias='TechSupport'
    )
    streaming_tv: Literal['No', 'Yes', 'No internet service'] = Field(
        description='Se o cliente possui streaming de TV', alias='StreamingTV'
    )
    streaming_movies: Literal['No', 'Yes', 'No internet service'] = Field(
        description='Se o cliente possui streaming de filmes',
        alias='StreamingMovies',
    )
    contract: Literal['Month-to-month', 'One year', 'Two year'] = Field(
        description='Tipo de contrato do cliente', alias='Contract'
    )
    paperless_billing: Literal['Yes', 'No'] = Field(
        description='Se o cliente tem faturamento sem papel',
        alias='PaperlessBilling',
    )
    payment_method: Literal[
        'Electronic check',
        'Mailed check',
        'Bank transfer (automatic)',
        'Credit card (automatic)',
    ] = Field(
        description='Método de pagamento do cliente', alias='PaymentMethod'
    )
    monthly_charges: float = Field(
        description='Valor mensal do cliente', alias='MonthlyCharges'
    )
    total_charges: float = Field(
        description='Valor total do cliente', alias='TotalCharges'
    )


class PredictionResponse(BaseModel):
    prediction: Literal['Yes', 'No'] = Field(description='Previsão do modelo')
    probability: float = Field(
        description='Probabilidade da previsão',
    )

    @field_validator('probability')
    @classmethod
    def round_proba(cls, value: float):
        return round(value, 4)


class BatchPredictionResponse(BaseModel):
    predictions: list[PredictionResponse]


class BatchCustomerDataRequest(BaseModel):
    customers: list[PredictionRequest]
