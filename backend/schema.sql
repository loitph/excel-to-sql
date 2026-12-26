DROP TABLE IF EXISTS sales, by_year, by_region, by_month, by_category, by_segment, by_channel, by_product;

CREATE TABLE sales (
    id            INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    order_id      TEXT             NOT NULL,
    order_date    DATE             NOT NULL,
    year          INTEGER          NOT NULL,
    month         TEXT             NOT NULL,
    customer_id   TEXT,
    segment       TEXT             NOT NULL,
    store_id      TEXT             NOT NULL,
    region        TEXT             NOT NULL,
    product_id    TEXT             NOT NULL,
    product_name  TEXT             NOT NULL,
    category      TEXT             NOT NULL,
    channel       TEXT             NOT NULL,
    quantity      INTEGER          NOT NULL,
    unit_price    DOUBLE PRECISION NOT NULL,
    unit_cost     DOUBLE PRECISION NOT NULL,
    discount      DOUBLE PRECISION NOT NULL,
    revenue       DOUBLE PRECISION NOT NULL,
    profit        DOUBLE PRECISION NOT NULL
);

CREATE TABLE by_year (
    year              INTEGER          PRIMARY KEY,
    revenue           DOUBLE PRECISION NOT NULL,
    profit            DOUBLE PRECISION NOT NULL,
    orders            INTEGER          NOT NULL,
    margin_percent    DOUBLE PRECISION,
    target            DOUBLE PRECISION,
    revenue_last_year DOUBLE PRECISION,
    target_percent    DOUBLE PRECISION,
    status            TEXT             NOT NULL,
    growth_percent    DOUBLE PRECISION
);

CREATE TABLE by_region (
    year              INTEGER          NOT NULL,
    region            TEXT             NOT NULL,
    revenue           DOUBLE PRECISION NOT NULL,
    profit            DOUBLE PRECISION NOT NULL,
    orders            INTEGER          NOT NULL,
    margin_percent    DOUBLE PRECISION,
    target            DOUBLE PRECISION,
    revenue_last_year DOUBLE PRECISION,
    target_percent    DOUBLE PRECISION,
    status            TEXT             NOT NULL,
    growth_percent    DOUBLE PRECISION,
    PRIMARY KEY (year, region)
);

CREATE TABLE by_month (
    year              INTEGER          NOT NULL,
    month             TEXT             NOT NULL,
    region            TEXT             NOT NULL,
    revenue           DOUBLE PRECISION NOT NULL,
    profit            DOUBLE PRECISION NOT NULL,
    orders            INTEGER          NOT NULL,
    margin_percent    DOUBLE PRECISION,
    target            DOUBLE PRECISION,
    revenue_last_year DOUBLE PRECISION,
    target_percent    DOUBLE PRECISION,
    status            TEXT             NOT NULL,
    growth_percent    DOUBLE PRECISION,
    PRIMARY KEY (year, month, region)
);

CREATE TABLE by_category (
    year           INTEGER          NOT NULL,
    category       TEXT             NOT NULL,
    revenue        DOUBLE PRECISION NOT NULL,
    profit         DOUBLE PRECISION NOT NULL,
    orders         INTEGER          NOT NULL,
    margin_percent DOUBLE PRECISION,
    PRIMARY KEY (year, category)
);

CREATE TABLE by_segment (
    year           INTEGER          NOT NULL,
    segment        TEXT             NOT NULL,
    revenue        DOUBLE PRECISION NOT NULL,
    profit         DOUBLE PRECISION NOT NULL,
    orders         INTEGER          NOT NULL,
    margin_percent DOUBLE PRECISION,
    PRIMARY KEY (year, segment)
);

CREATE TABLE by_channel (
    year           INTEGER          NOT NULL,
    channel        TEXT             NOT NULL,
    revenue        DOUBLE PRECISION NOT NULL,
    profit         DOUBLE PRECISION NOT NULL,
    orders         INTEGER          NOT NULL,
    margin_percent DOUBLE PRECISION,
    PRIMARY KEY (year, channel)
);

CREATE TABLE by_product (
    year           INTEGER          NOT NULL,
    product_name   TEXT             NOT NULL,
    category       TEXT             NOT NULL,
    revenue        DOUBLE PRECISION NOT NULL,
    profit         DOUBLE PRECISION NOT NULL,
    orders         INTEGER          NOT NULL,
    margin_percent DOUBLE PRECISION,
    PRIMARY KEY (year, product_name, category)
);
