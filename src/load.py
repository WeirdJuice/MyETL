import logging
import os
import pandas as pd
import psycopg2
from psycopg2.extras import execute_values


logger = logging.getLogger(__name__)


DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


def insert_data(connection, df):
    query = """
        INSERT INTO public.binance_klines (
            open_time,
            open_price,
            high_price,
            low_price,
            close_price,
            volume,
            close_time,
            quote_asset_volume,
            number_of_trades,
            taker_buy_base_volume,
            taker_buy_quote_volume,
            symbol,
            interval
        )
        VALUES %s

        ON CONFLICT (open_time)
        DO UPDATE SET
            open_price = EXCLUDED.open_price,
            high_price = EXCLUDED.high_price,
            low_price = EXCLUDED.low_price,
            close_price = EXCLUDED.close_price,
            volume = EXCLUDED.volume,
            close_time = EXCLUDED.close_time,
            quote_asset_volume = EXCLUDED.quote_asset_volume,
            number_of_trades = EXCLUDED.number_of_trades,
            taker_buy_base_volume = EXCLUDED.taker_buy_base_volume,
            taker_buy_quote_volume = EXCLUDED.taker_buy_quote_volume,
            symbol = EXCLUDED.symbol,
            interval = EXCLUDED.interval;
    """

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
        "symbol",
        "interval"
    ]

    values = [
        tuple(row)
        for row in df[columns].itertuples(
            index=False,
            name=None
        )
    ]

    if not values:
        logger.warning("No records to insert")
        return

    with connection.cursor() as cursor:
        execute_values(
            cursor,
            query,
            values
        )

    logger.info("Loaded %s records into PostgreSQL", len(values))


def load(df):
    if not isinstance(df, pd.DataFrame):
        raise TypeError("load() expects a pandas DataFrame")

    if df.empty:
        logger.warning("DataFrame is empty. Nothing to load.")
        return

    if not all([DB_NAME, DB_USER, DB_PASSWORD]):
        raise ValueError("Database environment variables are not configured")

    connection = None

    try:
        logger.info(
            "Connecting to PostgreSQL at %s:%s", DB_HOST, DB_PORT)

        connection = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )

        logger.info("PostgreSQL connection established")

        insert_data(connection, df)

        connection.commit()

        logger.info("Load completed successfully")

    except Exception as error:
        if connection:
            connection.rollback()

        logger.exception("Load failed: %s", error)
        raise

    finally:
        if connection:
            connection.close()
            logger.info("PostgreSQL connection closed")