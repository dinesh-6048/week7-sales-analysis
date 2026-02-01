import pandas as pd

def generate_excel(stats, monthly, category):
    with pd.ExcelWriter("data/reports/sales_report.xlsx") as writer:
        pd.DataFrame([stats]).to_excel(writer, sheet_name="Summary", index=False)
        monthly.to_excel(writer, sheet_name="Monthly Sales")
        category.to_excel(writer, sheet_name="Category Sales")
