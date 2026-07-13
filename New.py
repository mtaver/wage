import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------------
# Page Configuration
# -------------------------------------
st.set_page_config(
    page_title="Global Minimum Wage Dashboard",
    page_icon="🌍",
    layout="wide"
)

# -------------------------------------
# Load Data
# -------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("global_minimum_wage.csv")
    return df

df = load_data()

# -------------------------------------
# Sidebar
# -------------------------------------
st.sidebar.title("Dashboard Filters")

year = st.sidebar.selectbox(
    "Select Year",
    sorted(df["Year"].unique())
)

df = df[df["Year"] == year]

countries = st.sidebar.multiselect(
    "Select Countries",
    options=sorted(df["Country"].unique()),
    default=[]
)

if countries:
    df = df[df["Country"].isin(countries)]

# -------------------------------------
# Dashboard Title
# -------------------------------------
st.title("🌍 Global Minimum Wage Dashboard")

st.markdown("### Explore minimum wage across countries")

# -------------------------------------
# KPI Cards
# -------------------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Countries",
    len(df)
)

col2.metric(
    "Average Monthly Wage (USD)",
    f"${df['Minimum_Wage_USD_Monthly'].mean():,.2f}"
)

col3.metric(
    "Highest Wage",
    f"${df['Minimum_Wage_USD_Monthly'].max():,.2f}"
)

col4.metric(
    "Lowest Wage",
    f"${df['Minimum_Wage_USD_Monthly'].min():,.2f}"
)

st.divider()

# -------------------------------------
# Top 10 Highest Minimum Wage
# -------------------------------------
top10 = df.sort_values(
    "Minimum_Wage_USD_Monthly",
    ascending=False
).head(10)

fig1 = px.bar(
    top10,
    x="Country",
    y="Minimum_Wage_USD_Monthly",
    color="Minimum_Wage_USD_Monthly",
    title="Top 10 Highest Minimum Wage Countries",
    text_auto=".2f"
)

fig1.update_layout(height=500)

st.plotly_chart(fig1, use_container_width=True)

# -------------------------------------
# Bottom 10 Countries
# -------------------------------------
bottom10 = df.sort_values(
    "Minimum_Wage_USD_Monthly"
).head(10)

fig2 = px.bar(
    bottom10,
    x="Country",
    y="Minimum_Wage_USD_Monthly",
    color="Minimum_Wage_USD_Monthly",
    title="Bottom 10 Minimum Wage Countries",
    text_auto=".2f"
)

fig2.update_layout(height=500)

st.plotly_chart(fig2, use_container_width=True)

# -------------------------------------
# Currency Distribution
# -------------------------------------
currency_count = (
    df["Currency"]
    .value_counts()
    .reset_index()
)

currency_count.columns = ["Currency", "Count"]

fig3 = px.pie(
    currency_count,
    names="Currency",
    values="Count",
    title="Currency Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

# -------------------------------------
# Wage Distribution Histogram
# -------------------------------------
fig4 = px.histogram(
    df,
    x="Minimum_Wage_USD_Monthly",
    nbins=25,
    title="Monthly Minimum Wage Distribution"
)

st.plotly_chart(fig4, use_container_width=True)

# -------------------------------------
# Scatter Plot
# -------------------------------------
fig5 = px.scatter(
    df,
    x="Minimum_Wage_Local",
    y="Minimum_Wage_USD_Monthly",
    hover_name="Country",
    color="Currency",
    size="Minimum_Wage_USD_Monthly",
    title="Local Wage vs USD Equivalent"
)

st.plotly_chart(fig5, use_container_width=True)

# -------------------------------------
# Data Table
# -------------------------------------
st.subheader("Dataset")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

# -------------------------------------
# Download Button
# -------------------------------------
csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Filtered Data",
    csv,
    "Filtered_Global_Minimum_Wage.csv",
    "text/csv"
)