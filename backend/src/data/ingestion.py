from pathlib import Path
import pandas as pd
import time


def validate_csv_file(file_path: str | Path) -> Path:
    """Validate that the provided path exists, is a file, and is a csv."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File path {path} doesn't exists.")

    elif not path.is_file():
        raise ValueError(f"file path {path} is not a file.")

    elif path.suffix.lower() != ".csv":
        raise ValueError(f"file path provided is not a csv. Recived: {path.suffix.lower()} ")

    return path


def load_csv(file_path: str | Path) -> pd.DataFrame:
    """Load csv dataset into a pandas dataframe."""

    start = time.time()
    validated_path = validate_csv_file(file_path)

    try:
        df = pd.read_csv(validated_path)
    except pd.errors.EmptyDataError as error:
        raise ValueError("this dataset is empty") from error

    print("=" * 70)
    print(f"Dataset loaded: {validated_path.stem}")
    print(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")

    elapsed_time = time.time() - start
    print(f"Data is loaded in: {elapsed_time:.2f} seconds")
    print("=" * 70)

    return df


def save_processed_data(df: pd.DataFrame, output_path: str | Path) -> Path:
    """Save the processed DataFrame as a CSV file."""

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(path, index=False)

    print("=" * 70)
    print(f"Processed dataset saved: {path}")
    print(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")
    print("=" * 70)

    return path