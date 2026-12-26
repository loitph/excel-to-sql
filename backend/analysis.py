from dataclasses import fields
from pathlib import Path

import numpy as np
import pandas as pd

from backend import database
from backend.models import (
  CategorySummary,
  ChannelSummary,
  MonthSummary,
  ProductSummary,
  RegionSummary,
  Sale,
  SegmentSummary,
  YearSummary,
)

INPUT = Path("data/input")

SUMMARY_DTOS = {
  "by_year": YearSummary,
  "by_region": RegionSummary,
  "by_month": MonthSummary,
  "by_category": CategorySummary,
  "by_segment": SegmentSummary,
  "by_channel": ChannelSummary,
  "by_product": ProductSummary,
}


def tidy_columns(df):
  df.columns = df.columns.str.lower().str.replace(" ", "_")
  return df.rename(columns={"qty": "quantity", "discount_%": "discount"})


def read_sales():
  old = pd.read_excel(INPUT / "sales_2024_2025.xlsx", sheet_name=None)  # {"2024": table, "2025": table}
  new = pd.read_excel(INPUT / "sales_2026.xlsx")
  tables = [tidy_columns(df) for df in [old["2024"], old["2025"], new]]
  return pd.concat(tables, ignore_index=True)


def clean_sales(sales):
  sales = sales.dropna(subset=["order_date", "quantity"])
  sales = sales.drop_duplicates()
  sales["quantity"] = sales["quantity"].astype(int)
  sales["discount"] = np.where(sales["discount"] > 1, sales["discount"] / 100, sales["discount"])
  return sales


def join_tables(sales):
  products = tidy_columns(pd.read_excel(INPUT / "products.xlsx"))
  stores = tidy_columns(pd.read_excel(INPUT / "stores_targets.xlsx", sheet_name="Stores"))
  customers = tidy_columns(pd.read_excel(INPUT / "customers.xlsx"))
  customers = customers.drop_duplicates("customer_id", keep="last")

  sales = sales.merge(products, on="product_id", how="inner")

  sales = sales.merge(stores[["store_id", "region"]], on="store_id", how="left")
  sales = sales.merge(customers[["customer_id", "segment"]], on="customer_id", how="left")
  sales[["region", "segment"]] = sales[["region", "segment"]].fillna("Unknown")
  return sales


def add_measures(sales):
  sales["revenue"] = sales["quantity"] * sales["unit_price"] * (1 - sales["discount"])
  sales["profit"] = sales["revenue"] - sales["quantity"] * sales["unit_cost"]
  sales["year"] = sales["order_date"].dt.year
  sales["month"] = sales["order_date"].dt.strftime("%Y-%m")
  return sales


def read_targets():
  targets = tidy_columns(pd.read_excel(INPUT / "stores_targets.xlsx", sheet_name="Targets"))
  targets = targets.melt(id_vars=["region", "year"], var_name="month", value_name="target")
  dates = pd.to_datetime(targets["year"].astype(str) + "-" + targets["month"], format="%Y-%b")
  targets["month"] = dates.dt.strftime("%Y-%m")
  return targets


def summarise(sales, columns):
  table = sales.groupby(columns, as_index=False).agg(
    revenue=("revenue", "sum"),
    profit=("profit", "sum"),
    orders=("order_id", "nunique"),
  )
  table["margin_percent"] = table["profit"] / table["revenue"] * 100
  return table


def add_comparisons(table):
  table["target_percent"] = table["revenue"] / table["target"] * 100
  table["status"] = np.where(table["revenue"] >= table["target"], "Met", "Missed")
  table["growth_percent"] = (table["revenue"] / table["revenue_last_year"] - 1) * 100
  return table


def build_summaries(sales):
  by_month = summarise(sales, ["year", "month", "region"])
  by_month = by_month.merge(read_targets(), on=["year", "month", "region"], how="left")
  by_month["revenue_last_year"] = by_month.groupby("region")["revenue"].shift(12)

  extra = ["target", "revenue_last_year"]
  by_region = summarise(sales, ["year", "region"])
  by_region = by_region.merge(by_month.groupby(["year", "region"], as_index=False)[extra].sum(min_count=1))
  by_year = summarise(sales, ["year"])
  by_year = by_year.merge(by_month.groupby("year", as_index=False)[extra].sum(min_count=1))

  by_product = summarise(sales, ["year", "product_name", "category"])
  by_product = by_product.sort_values(["year", "revenue"], ascending=[True, False])

  tables = {
    "by_year": add_comparisons(by_year),
    "by_region": add_comparisons(by_region),
    "by_month": add_comparisons(by_month),
    "by_category": summarise(sales, ["year", "category"]),
    "by_segment": summarise(sales, ["year", "segment"]),
    "by_channel": summarise(sales, ["year", "channel"]),
    "by_product": by_product,
  }
  return {name: table.round(1) for name, table in tables.items()}


def to_dtos(table, dto):
  columns = [field.name for field in fields(dto)]
  table = table[columns].astype(object)
  table = table.where(table.notna(), None)
  return [dto(**row) for row in table.to_dict("records")]


def run_analysis():
  raw = read_sales()
  sales = add_measures(join_tables(clean_sales(raw)))

  rows = {name: to_dtos(table, SUMMARY_DTOS[name]) for name, table in build_summaries(sales).items()}
  rows["sales"] = to_dtos(sales.assign(order_date=sales["order_date"].dt.date), Sale)
  database.save(rows)

  print(f"Read {len(raw):,} sales rows, kept {len(sales):,} after cleaning.")
  print(f"Saved {len(rows)} tables in the database: {', '.join(rows)}")


if __name__ == "__main__":
  run_analysis()
