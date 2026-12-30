# Task 2 – Superstore Sales Analysis
# Run from project root after installing requirements.
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

DATA = Path('dataset/Sample - Superstore.csv')
OUT = Path('charts'); OUT.mkdir(exist_ok=True)
df = pd.read_csv(DATA, encoding='latin1')
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
for col in ['Sales','Profit','Quantity','Discount']:
    df[col] = pd.to_numeric(df[col], errors='coerce')
print('Dataset shape:', df.shape)
print('Missing values:', int(df.isna().sum().sum()))
print('Duplicate rows:', int(df.duplicated().sum()))
sales, profit = df['Sales'].sum(), df['Profit'].sum()
orders = df['Order ID'].nunique()
print(f'Total sales: ${sales:,.2f}; Total profit: ${profit:,.2f}; Orders: {orders:,}')
# For all seven charts and the full narrative, open notebook/sales_analysis.ipynb.
