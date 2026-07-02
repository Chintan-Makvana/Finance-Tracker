import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# 1. Setup Data
if not os.path.exists('transactions.csv'):
    data = {
        'Date': ['2026-06-01', '2026-06-05', '2026-06-10'],
        'Category': ['Food', 'Rent', 'Entertainment'],
        'Amount': [500, 1500, 2000]
    }
    pd.DataFrame(data).to_csv('transactions.csv', index=False)

df = pd.read_csv('transactions.csv')
df['Date'] = pd.to_datetime(df['Date'])

# 2. UI Layout
st.title("Personal Finance Tracker")

# Metrics
total_spent = df['Amount'].sum()
st.metric("Total Expenses", f"₹{total_spent}")

# Visualization
st.subheader("Spending by Category")
fig, ax = plt.subplots()
df.groupby('Category')['Amount'].sum().plot(kind='pie', ax=ax, autopct='%1.1f%%')
st.pyplot(fig)

# Data View
st.subheader("Transaction History")
st.dataframe(df)

# Prediction Logic
st.subheader("Monthly Savings Prediction")
monthly_income = st.number_input("Enter your Monthly Income", value=0)
avg_spend = df['Amount'].mean() * 30  # Simple projection
projected_savings = monthly_income - avg_spend
st.write(f"Estimated Savings: ₹{projected_savings:.2f}")

