import pandas as pd
from fpdf import FPDF
from datetime import datetime

# Read dataset
data = pd.read_csv("sales_data.csv")

total_sales = data["Sales"].sum()
average_sales = data["Sales"].mean()

# Create PDF
pdf = FPDF()
pdf.add_page()

# Title
pdf.set_font("Arial", "B", 16)
pdf.cell(200, 10, "Sales Report", ln=True, align="C")

# Date
pdf.set_font("Arial", size=12)
pdf.cell(200, 10, f"Date: {datetime.now().date()}", ln=True)

pdf.ln(10)
pdf.set_font("Arial", "B", 12)

# Table Header
pdf.cell(90,10,"Product",1)
pdf.cell(90,10,"Sales",1)
pdf.ln()

pdf.set_font("Arial", size=12)

for index, row in data.iterrows():
    pdf.cell(90,10,row["Product"],1)
    pdf.cell(90,10,str(row["Sales"]),1)
    pdf.ln()
    pdf.ln(10)

pdf.set_font("Arial","B",12)
pdf.cell(200,10,"Summary",ln=True)

pdf.set_font("Arial",size=12)
pdf.cell(200,10,f"Total Sales: {total_sales}",ln=True)
pdf.cell(200,10,f"Average Sales: {average_sales}",ln=True)
pdf.output("sales_report.pdf")

print("Report Generated Successfully!")