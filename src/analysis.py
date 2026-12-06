from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "tile_sales.csv"
CHART_DIR = ROOT / "outputs" / "charts"
CHART_DIR.mkdir(parents=True, exist_ok=True)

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

def main():
    data = load_data()
    revenue = data["net_revenue_kes"].sum()
    profit = data["gross_profit_kes"].sum()
    margin = profit / revenue * 100 if revenue else 0
    print("\\nTILE SHOP BUSINESS SUMMARY")
    print("=" * 35)
    print(f"Transactions: {data['transaction_id'].nunique():,}")
    print(f"Boxes sold: {data['quantity_boxes'].sum():,}")
    print(f"Net revenue: KES {revenue:,.0f}")
    print(f"Gross profit: KES {profit:,.0f}")
    print(f"Gross margin: {margin:.1f}%")
    print("\\nRevenue by branch:")
    print(data.groupby("branch")["net_revenue_kes"].sum().sort_values(ascending=False).round(0).to_string())

    charts = [
        (data.groupby("month")["net_revenue_kes"].sum(), "Monthly Net Revenue", "line", "monthly_revenue.png"),
        (data.groupby("tile_type")["net_revenue_kes"].sum().sort_values(), "Revenue by Tile Type", "barh", "revenue_by_tile_type.png"),
        (data.groupby("branch")["gross_profit_kes"].sum().sort_values(), "Gross Profit by Branch", "barh", "profit_by_branch.png")
    ]
    for series, title, kind, filename in charts:
        plt.figure(figsize=(10, 5))
        if kind == "line":
            series.plot(kind=kind, marker="o")
        else:
            series.plot(kind=kind)
        plt.title(title)
        plt.ylabel("KES")
        plt.tight_layout()
        plt.savefig(CHART_DIR / filename, dpi=150)
        plt.close()
    print(f"\\nCharts saved in {CHART_DIR}")

if __name__ == "__main__":
    main()
