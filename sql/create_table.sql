CREATE TABLE IF NOT EXISTS public.binance_klines (
    open_time TIMESTAMPTZ PRIMARY KEY,
    open_price NUMERIC(20, 8) NOT NULL,
    high_price NUMERIC(20, 8) NOT NULL,
    low_price NUMERIC(20, 8) NOT NULL,
    close_price NUMERIC(20, 8) NOT NULL,
    volume NUMERIC(30, 8) NOT NULL,
    close_time TIMESTAMPTZ NOT NULL,
    quote_asset_volume NUMERIC(30, 8) NOT NULL,
    number_of_trades INTEGER NOT NULL,
    taker_buy_base_volume NUMERIC(30, 8) NOT NULL,
    taker_buy_quote_volume NUMERIC(30, 8) NOT NULL,
    symbol VARCHAR(20) NOT NULL,
    interval VARCHAR(10) NOT NULL
);