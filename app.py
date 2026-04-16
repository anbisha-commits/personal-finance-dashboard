import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import os

DATA_FILE = 'expenses.csv'
CATEGORIES = ["Housing", "Food", "Transport", "Utilities", "Entertainment", "Other"]

def load_data():
    if not os.path.exists(DATA_FILE):
        return pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])
    return pd.read_csv(DATA_FILE)

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

st.set_page_config(page_title="Personal Finance Tracker", page_icon="₹", layout="wide")

# Custom CSS for a more premium look
st.markdown("""
<style>
    .metric-value { font-size: 2rem !important; font-weight: bold !important; color: #1f77b4; }
    .stMetric { background-color: rgba(255, 255, 255, 0.05); padding: 15px; border-radius: 10px; border: 1px solid rgba(255, 255, 255, 0.1); }
</style>
""", unsafe_allow_html=True)

st.title("₹ Personal Finance Tracker Dashboard")

# --- SIDEBAR ---
st.sidebar.header("Settings & Inputs")
monthly_income = st.sidebar.number_input("Monthly Income (₹)", min_value=0.0, value=50000.0, step=1000.0)

st.sidebar.subheader("Add New Expense")
with st.sidebar.form("expense_form"):
    new_date = st.date_input("Date")
    new_category = st.selectbox("Category", CATEGORIES)
    new_amount = st.number_input("Amount (₹)", min_value=0.01, format="%.2f")
    new_desc = st.text_input("Description")
    submitted = st.form_submit_button("Add Expense")

# Load data
df = load_data()

# Handle new submission
if submitted:
    new_data = pd.DataFrame([{
        "Date": new_date.strftime('%Y-%m-%d'),
        "Category": new_category,
        "Amount": new_amount,
        "Description": new_desc
    }])
    df = pd.concat([df, new_data], ignore_index=True)
    save_data(df)
    st.sidebar.success("Expense added successfully!")
    st.rerun()

# --- MAIN DASHBOARD ---
# Convert date for filtering/sorting
if not df.empty:
    df['Date'] = pd.to_datetime(df['Date'])
    current_month = datetime.now().month
    current_year = datetime.now().year
    current_month_df = df[(df['Date'].dt.month == current_month) & (df['Date'].dt.year == current_year)]
else:
    current_month_df = pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])

total_expenses_month = current_month_df['Amount'].sum() if not current_month_df.empty else 0.0
current_savings = monthly_income - total_expenses_month

# Predicted savings calculation
current_month = datetime.now().month
current_year = datetime.now().year
days_in_month = pd.Period(f'{current_year}-{current_month}').days_in_month
today_day = datetime.now().day

if today_day > 0 and total_expenses_month > 0:
    avg_daily_expense = total_expenses_month / today_day
    predicted_expenses = avg_daily_expense * days_in_month
    predicted_savings = monthly_income - predicted_expenses
else:
    predicted_savings = current_savings

# --- KPIs ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Monthly Income", f"₹{monthly_income:,.2f}")
col2.metric("Expenses (Current Month)", f"₹{total_expenses_month:,.2f}")
col3.metric("Current Savings", f"₹{current_savings:,.2f}")
col4.metric("Predicted Savings (Month End)", f"₹{predicted_savings:,.2f}")

st.divider()

# --- CHARTS ---
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader("Expenses by Category")
    if not current_month_df.empty and total_expenses_month > 0:
        category_sum = current_month_df.groupby("Category")["Amount"].sum().reset_index()
        fig1 = px.pie(
            category_sum, 
            values='Amount', 
            names='Category', 
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig1.update_traces(textposition='inside', textinfo='percent+label')
        fig1.update_layout(margin=dict(t=0, b=0, l=0, r=0), showlegend=False)
        st.plotly_chart(fig1, use_container_width=True)
    else:
        st.info("No expenses this month. Add some expenses to see the breakdown!")

with col_chart2:
    st.subheader("Daily Spending")
    if not current_month_df.empty and total_expenses_month > 0:
        daily_sum = current_month_df.groupby(current_month_df['Date'].dt.date)["Amount"].sum().reset_index()
        fig2 = px.bar(
            daily_sum, 
            x='Date', 
            y='Amount',
            text='Amount',
            color_discrete_sequence=['#4facfe']
        )
        fig2.update_traces(texttemplate='₹%{text:.2s}', textposition='outside')
        fig2.update_layout(
            margin=dict(t=0, b=0, l=0, r=0),
            xaxis_title="",
            yaxis_title="Amount (₹)",
            plot_bgcolor="rgba(0,0,0,0)",
            bargap=0.2
        )
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("No expenses this month to show daily spending.")

st.divider()

# --- DATA TABLE ---
st.subheader("Recent Transactions")
if not df.empty:
    st.dataframe(
        df.sort_values(by="Date", ascending=False).head(50), 
        use_container_width=True,
        hide_index=True
    )
else:
    st.write("No transactions yet. Add your first expense from the sidebar.")
