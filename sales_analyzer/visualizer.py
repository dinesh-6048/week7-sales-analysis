import matplotlib.pyplot as plt
import os

def create_charts(monthly, category):
    os.makedirs("data/reports", exist_ok=True)

    monthly.plot(kind="line", marker="o", title="Monthly Sales Trend")
    plt.savefig("data/reports/monthly_sales.png")
    plt.clf()

    category.plot(kind="bar", title="Sales by Category")
    plt.savefig("data/reports/category_sales.png")
    plt.clf()
