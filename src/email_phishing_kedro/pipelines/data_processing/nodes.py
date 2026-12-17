import pandas as pd
from sklearn.model_selection import train_test_split


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw phishing dataset.

    Note: Original rows (including identical numerical feature rows) are kept
    to preserve the genuine distribution of real-world email feature counts.
    """
    df_clean = df.copy()
    # Drop any unexpected missing values if present
    df_clean = df_clean.dropna()
    # Ensure integer target label
    df_clean["label"] = df_clean["label"].astype(int)
    return df_clean


def split_data(
    df: pd.DataFrame,
    test_size: float = 0.2,
    random_state: int = 42,
):
    """Stratified train/test split preserving the 1.32% phishing class ratio."""
    X = df.drop(columns=["label"])
    y = df[["label"]]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )
    return X_train, X_test, y_train, y_test
