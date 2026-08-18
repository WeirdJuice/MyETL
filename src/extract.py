import json
import logging
import requests
import time

BASE_URL = "https://api.binance.com"
LIMIT = 100
RETRIES = 3
DELAY = 2
TIMEOUT = 30

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def get_data(
    symbol,
    interval,
    start_time,
    end_time=None
):

    params = {
        "symbol": symbol,
        "interval": interval,
        "limit": LIMIT,
        "startTime": start_time
    }

    if end_time is not None:
        params["endTime"] = end_time

    for attempt in range(1, RETRIES + 1):

        try:

            response = requests.get(
                f"{BASE_URL}/api/v3/klines",
                params=params,
                timeout=TIMEOUT
            )

            response.raise_for_status()

            return response.json()

        except requests.exceptions.RequestException as error:

            logger.warning(
                "Request failed: %s. Attempt %s/%s",
                error,
                attempt,
                RETRIES
            )

            if attempt < RETRIES:
                time.sleep(DELAY)

    raise RuntimeError("Failed to get data from Binance")


def extract(
    symbol,
    interval,
    start_time,
    end_time=None
):

    all_data = []
    current_start = start_time

    while True:
        logger.info("Requesting data from timestamp %s", current_start)

        data = get_data(
            symbol=symbol,
            interval=interval,
            start_time=current_start,
            end_time=end_time
        )

        if not data:
            logger.info("No more data available")
            break

        all_data.extend(data)

        logger.info("Received %s records. Total: %s", len(data), len(all_data))
        last_open_time = data[-1][0]

        current_start = last_open_time + 1
        if len(data) < LIMIT:
            break

        if (end_time is not None and current_start >= end_time):
            break

    return all_data
