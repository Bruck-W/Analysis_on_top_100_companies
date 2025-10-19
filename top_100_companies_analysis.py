# Fortune 100 Companies Analysis
# Author: Bruck Woldehana
# Description: Analyze Fortune 100 companies to identify industries with highest revenues, profits, and profit margins

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------
# Load Dataset
# ---------------------------
url = r'C:/Users/hp/OneDrive/Documents/fortune_100_companies.csv'
df = pd.read_csv(url)

# Optional: Keep only top 100 (if dataset is larger)
# df = df.head(100)

# Replace '-' with NaN
df.replace('-', np.nan, inplace=True)

# Check for missing values
print("Missing values per column:")
print(df.isnull().sum())

# Basic info about dataset
print("\nDataset shape:", df.shape)
print("\nPreview:")
print(df.head())

# ---------------------------
# Data Cleaning
# ---------------------------
# Clean REVENUES ($M)
df['REVENUES ($M)'] = df['REVENUES ($M)'].replace('[\$,]', '', regex=True).astype(float)

# Clean PROFITS ($M)
df['PROFITS ($M)'] = df['PROFITS ($M)'].replace('[\$,]', '', regex=True)  # remove $ and ,
df['PROFITS ($M)'] = df['PROFITS ($M)'].replace(r'\((.*)\)', r'-\1', regex=True)  # convert (123) -> -123
df['PROFITS ($M)'] = df['PROFITS ($M)'].astype(float)

# Calculate Profit Margin (%)
df['Profit Margin (%)'] = (df['PROFITS ($M)'] / df['REVENUES ($M)']) * 100

# ---------------------------
# Experiment 1: Top Industries
# ---------------------------
industry_stats = df.groupby('INDUSTRY').agg({
    'PROFITS ($M)': 'sum',
    'REVENUES ($M)': 'sum',
    'Profit Margin (%)': 'mean'
}).reset_index()

top_profit_industries = industry_stats.sort_values(by='PROFITS ($M)', ascending=False)
top_margin_industries = industry_stats.sort_values(by='Profit Margin (%)', ascending=False)

print('Top 10 industries by total profit:')
print(top_profit_industries.head(10))

print('\nTop 10 industries by average profit margin:')
print(top_margin_industries.head(10))

# ---------------------------
# Experiment 2: Top Companies by Revenue & Profit
# ---------------------------
top_companies_revenue = df.sort_values(by='REVENUES ($M)', ascending=False).head(10)
top_companies_profit = df.sort_values(by='PROFITS ($M)', ascending=False).head(10)

print('\nTop 10 Companies by Revenue:')
print(top_companies_revenue[['COMPANY', 'REVENUES ($M)', 'INDUSTRY']])

print('\nTop 10 Companies by Profit:')
print(top_companies_profit[['COMPANY', 'PROFITS ($M)', 'INDUSTRY']])

# ---------------------------
# Experiment 3: Visualizations
# ---------------------------
plt.figure(figsize=(12,6))
sns.barplot(x='PROFITS ($M)', y='INDUSTRY', data=top_profit_industries.head(10), palette='viridis')
plt.title('Top 10 Industries by Total Profit')
plt.xlabel('Total Profit ($M)')
plt.ylabel('Industry')
plt.tight_layout()
plt.show()

plt.figure(figsize=(12,6))
sns.barplot(x='Profit Margin (%)', y='INDUSTRY', data=top_margin_industries.head(10), palette='magma')
plt.title('Top 10 Industries by Average Profit Margin')
plt.xlabel('Average Profit Margin (%)')
plt.ylabel('Industry')
plt.tight_layout()
plt.show()

plt.figure(figsize=(12,6))
sns.scatterplot(x='REVENUES ($M)', y='PROFITS ($M)', hue='INDUSTRY', data=df, palette='tab10', s=100)
plt.title('Revenue vs Profit by Company')
plt.xlabel('Revenue ($M)')
plt.ylabel('Profit ($M)')
plt.legend(bbox_to_anchor=(1.05,1), loc='upper left')
plt.tight_layout()
plt.show()

# ---------------------------
# Optional: Save cleaned dataset
# ---------------------------
# df.to_csv(r'C:/Users/hp/OneDrive/Documents/fortune_100_companies_cleaned.csv', index=False)
