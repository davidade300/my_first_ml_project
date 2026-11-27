import numpy as np
import pandas as pd
from pandas import Series


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    limpa strings vazias no dataset

    Blank string content is identified by the function's regular-expression
    replacement rule and converted to pandas missing values. Columns outside the
    string dtype selection are left unchanged.

    Args:
        df: DataFrame whose string-typed columns are inspected and normalized.

    Returns:
        The DataFrame after matching blank string entries have been replaced with
        pandas missing values.

    Raises:
        None.
    """
    df = df.copy()
    if 'TotalCharges' in df.columns:
        total_charges: Series = df['TotalCharges']
        total_charges = total_charges.replace(
            to_replace=r'^\s*$%', value=pd.NA, regex=True
        )
        total_charges = pd.to_numeric(total_charges, errors='coerce')
        total_charges.fillna(total_charges.median())

    # for col in df.select_dtypes(include=np.number).columns:
    return df
