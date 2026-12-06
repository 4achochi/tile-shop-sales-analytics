from pathlib import Path
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "tile_sales.csv"

st.set_page_config(page_title="Tile Shop Analytics", page_icon="🧱", layout="wide")
st.title("🧱 Tile Shop Sales & Business Analytics")
st.caption("5,000 simulated Kenyan sales transactions. All monetary values are in KES.")

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH, parse_dates=["sale_date"])
    data = data.drop_duplicates(subset="transaction_id").copy()
    data["gross_sales_kes"] = data["quantity_boxes"] * data["unit_selling_price_kes"]
    data["discount_kes"] = data["gross_sales_kes"] * data["discount_pct"]
    data["net_revenue_kes"] = data["gross_sales_kes"] - data["discount_kes"]
    data["cost_of_goods_kes"] = data["quantity_boxes"] * data["unit_cost_kes"]
    data["gross_profit_kes"] = data["net_revenue_kes"] - data["cost_of_goods_kes"]
    data["month"] = data["sale_date"].dt.to_period("M").astype(str)
    return data

df = load_data()
st.sidebar.header("Dashboard filters")
branches = st.sidebar.multiselect("Branch", sorted(df.branch.unique()), default=sorted(df.branch.unique()))
types = st.sidebar.multiselect("Tile type", sorted(df.tile_type.unique()), default=sorted(df.tile_type.unique()))
segments = st.sidebar.multiselect("Customer type", sorted(df.customer_type.unique()), default=sorted(df.customer_type.unique()))
date_range = st.sidebar.date_input("Sale date range", [df.sale_date.min().date(), df.sale_date.max().date()])

filtered = df[
    df.branch.isin(branches) & df.tile_type.isin(types) & df.customer_type.isin(segments)
    & df.sale_date.dt.date.between(date_range[0], date_range[1])
]
if filtered.empty:
    st.warning("No sales match these filters. Widen your selections.")
    st.stop()

revenue = filtered.net_revenue_kes.sum()
profit = filtered.gross_profit_kes.sum()
margin = profit / revenue * 100 if revenue else 0
a,b,c,d = st.columns(4)
a.metric("Net revenue", f"KES {revenue:,.0f}")
b.metric("Gross profit", f"KES {profit:,.0f}")
c.metric("Gross margin", f"{margin:.1f}%")
d.metric("Boxes sold", f"{filtered.quantity_boxes.sum():,}")

left,right = st.columns(2)
with left:
    st.subheader("Monthly net revenue")
    st.line_chart(filtered.groupby("month").net_revenue_kes.sum())
with right:
    st.subheader("Revenue by tile type")
    st.bar_chart(filtered.groupby("tile_type").net_revenue_kes.sum().sort_values(ascending=False))

left,right = st.columns(2)
with left:
    st.subheader("Branch performance")
    branch = filtered.groupby("branch").agg(
        transactions=("transaction_id","nunique"),
        revenue_kes=("net_revenue_kes","sum"),
        gross_profit_kes=("gross_profit_kes","sum"),
        boxes_sold=("quantity_boxes","sum")
    ).sort_values("revenue_kes", ascending=False)
    st.dataframe(branch.style.format({"revenue_kes":"KES {:,.0f}","gross_profit_kes":"KES {:,.0f}"}), use_container_width=True)
with right:
    st.subheader("Brand revenue")
    st.bar_chart(filtered.groupby("brand").net_revenue_kes.sum().sort_values(ascending=False))

st.subheader("Latest transactions")
st.dataframe(filtered.sort_values("sale_date", ascending=False).head(20), use_container_width=True)

st.subheader("Management observations")
st.write(f"- Top branch by revenue in the selected view: **{branch.index[0]}**.")
st.write(f"- Top tile type by revenue: **{filtered.groupby('tile_type').net_revenue_kes.sum().idxmax()}**.")
st.write(f"- Top brand by revenue: **{filtered.groupby('brand').net_revenue_kes.sum().idxmax()}**.")
st.info("Gross profit excludes rent, salaries, transport, taxes and other operating expenses. This is synthetic data, not actual shop performance.")
