import logging
from extract import extract
from transform import transform
from load import load


SYMBOL = "BTCUSDT"
INTERVAL = "1h"
START_TIME = 1754006400000
END_TIME = None


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def main():
    logger.info("ETL pipeline started")

    raw_data = extract(
        symbol=SYMBOL,
        interval=INTERVAL,
        start_time=START_TIME,
        end_time=END_TIME
    )

    logger.info("Extract completed: %s records", len(raw_data))
    transformed_data = transform(raw_data)
    logger.info("Transform completed: %s records", len(transformed_data))
    load(transformed_data)
    logger.info("ETL pipeline completed successfully")

if __name__ == "__main__":
    main()