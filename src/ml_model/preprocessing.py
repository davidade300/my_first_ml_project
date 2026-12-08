import numpy as np
import pandas as pd


def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    """Limpa os dados, preenche valores ausentes e remove duplicatas."""

    df = df.copy()

    if 'customerID' in df.columns:
        df = df.drop(columns=['customerID'])

    if 'TotalCharges' in df.columns:
        df['TotalCharges'] = df['TotalCharges'].replace(
            to_replace=r'^\s*$%', value=pd.NA, regex=True
        )
        df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
        df['TotalCharges'] = df['TotalCharges'].fillna(
            df['TotalCharges'].median()
        )

    for col in df.select_dtypes(include=np.number).columns:
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())

    categorical_cols = df.select_dtypes(include=['object', 'str']).columns
    for col in categorical_cols:
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].mode()[0])

    df = df.drop_duplicates()
    return df


def encode_target(df: pd.DataFrame, target_col: str = 'Churn') -> pd.DataFrame:
    """Codifica a coluna alvo no próprio DataFrame: Yes como 1 e demais valores como 0."""

    if target_col not in df.columns:
        raise KeyError(f"Coluna '{target_col}' não encontrada no DataFrame.")

    mapping = {'No': 0, 'Yes': 1}

    df[target_col] = df[target_col].map(mapping).fillna(0).astype(int)
    return df


def prepare_features(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Separa as variáveis preditoras da coluna alvo Churn."""

    df = df.copy()
    y = df['Churn']
    x = df.drop(columns=['Churn'])

    return x, y
