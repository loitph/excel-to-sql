import pandas as pd
import streamlit as st

from backend import queries

BLUE, ORANGE = "#257de0", "#f47230"

st.title("Sales analysis")
year = st.selectbox("Year", queries.years(), width=200)

total = queries.year_summary(year)
months = queries.revenue_by_month(year)
revenue, profit, margin, orders = st.columns(4)
growth = None if total.growth_percent is None else f"{total.growth_percent:.1f}% vs same months last year"
revenue.metric("Revenue", f"${total.revenue:,.0f}", delta=growth)
profit.metric("Profit", f"${total.profit:,.0f}")
margin.metric("Profit margin", f"{total.margin_percent:.1f}%")
orders.metric("Orders", f"{total.orders:,}")
st.caption(f"Data from {months[0].month} to {months[-1].month}. Scroll over a chart to zoom, double-click to reset.")

left, right = st.columns(2)
left.subheader("Revenue and target by month")
left.line_chart(pd.DataFrame(months), x="month", y=["revenue", "target"], color=[BLUE, ORANGE], y_label="US dollars")

right.subheader("Revenue and target by region")
regions = pd.DataFrame(queries.regions(year))
right.bar_chart(regions, x="region", y=["revenue", "target"], color=[BLUE, ORANGE], stack=False, y_label="US dollars")

left, right = st.columns(2)
left.subheader("Revenue by category")
categories = pd.DataFrame(queries.categories(year))
left.bar_chart(categories, x="category", y="revenue", color=BLUE, horizontal=True, sort="-revenue")

right.subheader("Revenue by customer segment")
segments = pd.DataFrame(queries.segments(year))
right.bar_chart(segments, x="segment", y="revenue", color=BLUE, horizontal=True, sort="-revenue")

st.subheader("Top 10 products")
top10 = pd.DataFrame(queries.top_products(year))
st.dataframe(top10.drop(columns="year"), hide_index=True)

st.subheader("Regions compared with their targets")
st.dataframe(regions.drop(columns="year"), hide_index=True)
