import pandas as pd

class SalesAnalyzer:

    def __init__(self, df):
        self.df = df

    def basic_stats(self):
        return {
            "Total Sales": self.df["total_amount"].sum(),
            "Average Order Value": round(self.df["total_amount"].mean(), 2),
            "Total Orders": len(self.df),
            "Unique Customers": self.df["customer_id"].nunique()
        }

    def sales_by_category(self):
        return self.df.groupby("category")["total_amount"].sum().sort_values(ascending=False)

    def monthly_sales(self):
        self.df["month"] = self.df["order_date"].dt.to_period("M")
        return self.df.groupby("month")["total_amount"].sum()
