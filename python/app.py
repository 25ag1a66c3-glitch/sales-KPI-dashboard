
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Sales KPI Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Sales KPI Dashboard")
st.markdown("### Sales Data Analysis and Performance")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("sales_data.csv")
    df['Sale_Date'] = pd.to_datetime(df['Sale_Date'])
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

# Region filter
regions = ["All"] + sorted(df['Region'].dropna().unique().tolist())
selected_region = st.sidebar.selectbox("Select Region", regions)

# Category filter
categories = ["All"] + sorted(df['Product_Category'].dropna().unique().tolist())
selected_category = st.sidebar.selectbox("Select Product Category", categories)

# Sales channel filter
channels = ["All"] + sorted(df['Sales_Channel'].dropna().unique().tolist())
selected_channel = st.sidebar.selectbox("Select Sales Channel", channels)

# Apply filters
filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[filtered_df['Region'] == selected_region]

if selected_category != "All":
    filtered_df = filtered_df[filtered_df['Product_Category'] == selected_category]

if selected_channel != "All":
    filtered_df = filtered_df[filtered_df['Sales_Channel'] == selected_channel]

# KPI calculations
total_sales = filtered_df['Sales_Amount'].sum()
total_quantity = filtered_df['Quantity_Sold'].sum()
average_sales = filtered_df['Sales_Amount'].mean()
average_discount = filtered_df['Discount'].mean() * 100
total_products = filtered_df['Product_ID'].nunique()
total_records = len(filtered_df)

# KPI cards
st.subheader("📌 Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"{total_sales:,.2f}")
col2.metric("Total Quantity Sold", f"{total_quantity:,}")
col3.metric("Average Sales", f"{average_sales:,.2f}" if total_records else "0.00")

col4, col5, col6 = st.columns(3)

col4.metric("Average Discount", f"{average_discount:.2f}%" if total_records else "0.00%")
col5.metric("Total Products", total_products)
col6.metric("Total Sales Records", total_records)

st.divider()

# Category-wise sales
st.subheader("📦 Category-wise Sales")

category_sales = filtered_df.groupby('Product_Category', as_index=False)['Sales_Amount'].sum()

fig1 = px.bar(
    category_sales,
    x='Product_Category',
    y='Sales_Amount',
    color='Product_Category',
    title="Sales by Product Category"
)

st.plotly_chart(fig1, use_container_width=True)

# Region-wise sales
st.subheader("🌍 Region-wise Sales")

region_sales = filtered_df.groupby('Region', as_index=False)['Sales_Amount'].sum()

fig2 = px.pie(
    region_sales,
    names='Region',
    values='Sales_Amount',
    title="Sales Distribution by Region"
)

st.plotly_chart(fig2, use_container_width=True)

# Monthly sales
st.subheader("📅 Monthly Sales")

monthly_sales = (
    filtered_df.groupby(filtered_df['Sale_Date'].dt.to_period('M'))['Sales_Amount']
    .sum()
    .reset_index()
)

monthly_sales['Sale_Date'] = monthly_sales['Sale_Date'].astype(str)

fig3 = px.line(
    monthly_sales,
    x='Sale_Date',
    y='Sales_Amount',
    markers=True,
    title="Monthly Sales Trend"
)

st.plotly_chart(fig3, use_container_width=True)

# Sales representative performance
st.subheader("👨‍💼 Sales Representative Performance")

rep_sales = filtered_df.groupby('Sales_Rep', as_index=False)['Sales_Amount'].sum()

fig4 = px.bar(
    rep_sales,
    x='Sales_Rep',
    y='Sales_Amount',
    color='Sales_Rep',
    title="Sales by Sales Representative"
)

st.plotly_chart(fig4, use_container_width=True)

# Sales channel comparison
st.subheader("🛒 Online vs Retail Sales")

channel_sales = filtered_df.groupby('Sales_Channel', as_index=False)['Sales_Amount'].sum()

fig5 = px.bar(
    channel_sales,
    x='Sales_Channel',
    y='Sales_Amount',
    color='Sales_Channel',
    title="Sales by Channel"
)

st.plotly_chart(fig5, use_container_width=True)

# Sales data table
st.subheader("📋 Sales Dataset")

st.dataframe(filtered_df, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("**Sales KPI Dashboard | Developed using Python, Streamlit, Pandas and Plotly**")
