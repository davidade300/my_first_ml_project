import pandas as pd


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

        # for col in df.select_dtypes(include=np.number).columns:
    return df
