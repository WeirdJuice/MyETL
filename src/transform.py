import json
import logging

import pandas as pd

input_file = "binance_raw.json"
output_file = "binance_transformed.json"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)


def create_dataframe(data):

    columns = [
        "open_time",
        "open_price",
        "high_price",
        "low_price",
        "close_price",
        "volume",
        "close_time",
        "quote_asset_volume",
        "number_of_trades",
        "taker_buy_base_volume",
        "taker_buy_quote_volume",
        "ignore"
    ]

    df = pd.DataFrame(
        data,
        columns=columns
    )

    logger.info(
        "DataFrame created: %s rows, %s columns",
        df.shape[0],
        df.shape[1]
    )

    return df


def transform_timestamps(df):

    df["open_time"] = pd.to_datetime(
        df["open_time"],
        unit="ms",
        utc=True
    )

    df["close_time"] = pd.to_datetime(
        df["close_time"],
        unit="ms",
        utc=True
    )

    logger.info(
        "Timestamps converted to datetime"
    )

    return df


def transform_numeric_columns(df):

    numeric_columns = [
        "open_price",
        "high_price",
        "low_price",
        "close_price",
        "volume",
        "quote_asset_volume",
        "number_of_trades",
        "taker_buy_base_volume",
        "taker_buy_quote_volume"
    ]

    for column in numeric_columns:

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    logger.info(
        "Numeric columns converted"
    )

    return df


def remove_unnecessary_columns(df):

    if "ignore" in df.columns:

        df = df.drop(
            columns=["ignore"]
        )

    logger.info(
        "Unnecessary columns removed"
    )

    return df


def remove_duplicates(df):

    before = len(df)

    df = df.drop_duplicates(
        subset=["open_time"]
    )

    after = len(df)

    removed = before - after

    logger.info(
        "Removed %s duplicate records",
        removed
    )

    return df

def handle_missing_values(df):

    before = len(df)

    df = df.dropna(
        subset=[
            "open_time",
            "close_time",
            "open_price",
            "high_price",
            "low_price",
            "close_price",
            "volume"
        ]
    )

    after = len(df)

    removed = before - after

    logger.info(
        "Removed %s records with missing values",
        removed
    )

    return df


def validate_ohlc(df):

    invalid_rows = (
        (df["high_price"] < df["open_price"]) |
        (df["high_price"] < df["close_price"]) |
        (df["high_price"] < df["low_price"]) |
        (df["low_price"] > df["open_price"]) |
        (df["low_price"] > df["close_price"])
    )

    invalid_count = invalid_rows.sum()

    if invalid_count > 0:

        logger.warning(
            "Found %s records with invalid OHLC values",
            invalid_count
        )

        df = df.loc[
            ~invalid_rows
        ].copy()

    else:

        logger.info(
            "OHLC validation passed"
        )

    return df


def validate_volume(df):

    invalid_rows = (
        (df["volume"] < 0) |
        (df["quote_asset_volume"] < 0) |
        (df["number_of_trades"] < 0)
    )

    invalid_count = invalid_rows.sum()

    if invalid_count > 0:

        logger.warning(
            "Found %s records with invalid volume values",
            invalid_count
        )

        df = df.loc[
            ~invalid_rows
        ].copy()

    else:

        logger.info(
            "Volume validation passed"
        )

    return df


def sort_data(df):

    df = df.sort_values(
        by="open_time"
    )

    df = df.reset_index(
        drop=True
    )

    logger.info(
        "Data sorted by open_time"
    )

    return df


def add_columns(df):

    # Trading pair
    df["symbol"] = "BTCUSDT"

    # Interval
    df["interval"] = "1h"

    logger.info(
        "Additional columns added"
    )

    return df

def transform(data):
    df = create_dataframe(data)
    df = transform_timestamps(df)
    df = transform_numeric_columns(df)
    df = remove_unnecessary_columns(df)
    df = remove_duplicates(df)
    df = handle_missing_values(df)
    df = validate_ohlc(df)
    df = validate_volume(df)
    df = sort_data(df)
    df = add_columns(df)
    logger.info(
        "Transformation completed: %s records",
        len(df)
    )
    return df



