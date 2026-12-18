from src.data.ingestion import load_csv
import pandas as pd

ARTICLE_COLUMNS = ["article_id", "product_code", "prod_name", "product_type_no", "product_type_name", "product_group_name",
                   "graphical_appearance_no", "graphical_appearance_name", "colour_group_code", "colour_group_name",
                   "perceived_colour_value_id", "perceived_colour_value_name", "perceived_colour_master_id",
                    "perceived_colour_master_name", "department_no", "department_name", "index_code", "index_name",
                    "index_group_no", "index_group_name", "section_no", "section_name", "garment_group_no",
                    "garment_group_name", "detail_desc"]

CUSTOMER_COLUMNS = ["customer_id", "FN", "Active", "club_member_status", "fashion_news_frequency",
                    "age", "postal_code"]

TRANSACTION_COLUMNS = ["t_dat", "customer_id", "article_id", "price", "sales_channel_id"]

SAMPLE_SUBMISSION_COLUMNS = ["customer_id", "prediction"]


def validate_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Generate a report of missing values and their missing percentages."""

    missing_values = df.isnull().sum()
    missing_values = missing_values[missing_values > 0]
    missing_percent = missing_values.div(len(df)).mul(100).round(2)

    missing_report = pd.DataFrame({
        "Columns": missing_values.index,
        "Missing": missing_values.values,
        "Missing %": missing_percent.values
    })

    missing_report = missing_report.sort_values(by="Missing", ascending=False).reset_index(drop=True)
    missing_report["Missing %"] = missing_report["Missing %"].astype(str) + "%"

    return missing_report


def validate_duplicated_values(df: pd.DataFrame) -> int:
    """Validate dupluicated rows in the dataframe."""

    count_values = int(df.duplicated().sum())

    return count_values


# -------------------------------------------------------------------------------------------------------------
# -------------------------------------------------------------------------------------------------------------


def check_columns(df: pd.DataFrame, expected_columns: list[str]) -> bool:
    """Check whether the DataFrame contains all expected columns."""

    return set(expected_columns).issubset(df.columns)


def check_unique_values(df: pd.DataFrame, column: str) -> bool:
    """Check whether all values in the specified column are unique."""

    if column not in df.columns:
        return False

    return df[column].notna().all() and df[column].is_unique


def validate_articles(articles: pd.DataFrame) -> dict:
    """Validate the articles dataset schema and article ID uniqueness."""

    return {
        "columns_valid": check_columns(articles, ARTICLE_COLUMNS),
        "article_id_unique": check_unique_values(articles, "article_id")
    }


def validate_customers(customers: pd.DataFrame) -> dict:
    """Validate the customers dataset schema and customer ID uniqueness."""

    return {
        "columns_valid": check_columns(customers, CUSTOMER_COLUMNS),
        "customer_id_unique": check_unique_values(customers, "customer_id")
    }


def validate_transactions(transactions: pd.DataFrame) -> dict:
    """Validate the transactions dataset schema and duplicate records."""

    return {
        "columns_valid": check_columns(transactions, TRANSACTION_COLUMNS),
        "duplicates_valid": not transactions.duplicated().any()
    }


def validate_sample_submission(sample_submission: pd.DataFrame) -> dict:
    """Validate the sample submission schema and customer ID uniqueness."""

    return {
        "columns_valid": check_columns(sample_submission, SAMPLE_SUBMISSION_COLUMNS),
        "customer_id_unique": check_unique_values(sample_submission, "customer_id")
    }


def validate_datasets(articles: pd.DataFrame, customers: pd.DataFrame,
    transactions: pd.DataFrame, sample_submission: pd.DataFrame) -> dict:
    """Validate all project datasets and collect their validation results."""

    return {
        "articles": validate_articles(articles),
        "customers": validate_customers(customers),
        "transactions": validate_transactions(transactions),
        "sample_submission": validate_sample_submission(sample_submission)
    }