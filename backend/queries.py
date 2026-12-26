from psycopg.rows import class_row

from backend.database import connect
from backend.models import (
    CategorySummary,
    ChannelSummary,
    MonthSummary,
    MonthTotal,
    ProductSummary,
    RegionSummary,
    SegmentSummary,
    YearSummary,
)


def fetch(dto, query, **params):
    with connect() as connection:
        cursor = connection.cursor(row_factory=class_row(dto))
        return cursor.execute(query, params).fetchall()


def years():
    with connect() as connection:
        return [year for (year,) in connection.execute("SELECT year FROM by_year ORDER BY year DESC")]


def year_summary(year):
    return fetch(YearSummary, "SELECT * FROM by_year WHERE year = %(year)s", year=year)[0]


def revenue_by_month(year):
    return fetch(MonthTotal, """
        SELECT month, SUM(revenue) AS revenue, SUM(target) AS target
        FROM by_month
        WHERE year = %(year)s
        GROUP BY month
        ORDER BY month
    """, year=year)


def regions(year):
    return fetch(RegionSummary, "SELECT * FROM by_region WHERE year = %(year)s ORDER BY region", year=year)


def categories(year):
    return fetch(CategorySummary, "SELECT * FROM by_category WHERE year = %(year)s ORDER BY revenue DESC", year=year)


def segments(year):
    return fetch(SegmentSummary, "SELECT * FROM by_segment WHERE year = %(year)s ORDER BY revenue DESC", year=year)


def top_products(year, limit=10):
    return fetch(ProductSummary, """
        SELECT * FROM by_product
        WHERE year = %(year)s
        ORDER BY revenue DESC
        LIMIT %(limit)s
    """, year=year, limit=limit)



def summary_tables():
    return {
        "by_year": fetch(YearSummary, "SELECT * FROM by_year ORDER BY year"),
        "by_region": fetch(RegionSummary, "SELECT * FROM by_region ORDER BY year, region"),
        "by_month": fetch(MonthSummary, "SELECT * FROM by_month ORDER BY month, region"),
        "by_category": fetch(CategorySummary, "SELECT * FROM by_category ORDER BY year, category"),
        "by_segment": fetch(SegmentSummary, "SELECT * FROM by_segment ORDER BY year, segment"),
        "by_channel": fetch(ChannelSummary, "SELECT * FROM by_channel ORDER BY year, channel"),
        "by_product": fetch(ProductSummary, "SELECT * FROM by_product ORDER BY year, revenue DESC"),
    }
