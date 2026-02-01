from sales_analyzer.data_loader import load_data
from sales_analyzer.data_cleaner import clean_data
from sales_analyzer.analyzer import SalesAnalyzer
from sales_analyzer.visualizer import create_charts
from sales_analyzer.reporter import generate_excel

DATA_PATH = "data/raw/sales_data.csv"

df = load_data(DATA_PATH)
df = clean_data(df)

analyzer = SalesAnalyzer(df)

stats = analyzer.basic_stats()
monthly = analyzer.monthly_sales()
category = analyzer.sales_by_category()

create_charts(monthly, category)
generate_excel(stats, monthly, category)

print("\n📊 SALES DATA ANALYSIS REPORT")
print("=" * 35)
for k, v in stats.items():
    print(f"{k}: {v}")
