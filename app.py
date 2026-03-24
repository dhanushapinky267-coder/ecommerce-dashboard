import streamlit as st
import pandas as pd
import anthropic

# --- Page config ---
st.set_page_config(
    page_title="E-Commerce Dashboard",
    page_icon="🛒",
    layout="wide",
)

# --- Load data ---
@st.cache_data
def load_data():
    df = pd.read_csv("ecommerce_data.csv", parse_dates=["order_date"])
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df

df = load_data()

# --- Sidebar Filters ---
st.sidebar.header("🔍 Filters")

min_date = df["order_date"].min().date()
max_date = df["order_date"].max().date()
date_range = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

categories = st.sidebar.multiselect(
    "Categories",
    options=df["category"].unique(),
    default=df["category"].unique(),
)

regions = st.sidebar.multiselect(
    "Regions",
    options=df["region"].unique(),
    default=df["region"].unique(),
)

statuses = st.sidebar.multiselect(
    "Order Status",
    options=df["status"].unique(),
    default=["Completed"],
)

# --- Apply Filters ---
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range[0] if isinstance(date_range, tuple) else date_range

filtered = df[
    (df["order_date"].dt.date >= start_date)
    & (df["order_date"].dt.date <= end_date)
    & (df["category"].isin(categories))
    & (df["region"].isin(regions))
    & (df["status"].isin(statuses))
]

# --- Title ---
st.title("🛒 AI-Powered E-Commerce Dashboard")
st.markdown("An interactive analytics dashboard built with Streamlit, Pandas, and Claude API.")

# --- KPI Metrics ---
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Revenue", f"${filtered['total'].sum():,.2f}")
with col2:
    st.metric("Total Orders", f"{len(filtered):,}")
with col3:
    avg_val = filtered["total"].mean() if len(filtered) > 0 else 0
    st.metric("Avg Order Value", f"${avg_val:,.2f}")
with col4:
    unique_customers = filtered["customer_id"].nunique()
    st.metric("Unique Customers", f"{unique_customers:,}")

st.divider()

# --- Charts Row 1 ---
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("📈 Monthly Revenue Trend")
    monthly_revenue = (
        filtered.groupby(filtered["order_date"].dt.to_period("M").astype(str))["total"]
        .sum()
        .reset_index()
    )
    monthly_revenue.columns = ["Month", "Revenue"]
    if not monthly_revenue.empty:
        st.line_chart(monthly_revenue.set_index("Month"))
    else:
        st.info("No data for the selected filters.")

with chart_col2:
    st.subheader("📊 Revenue by Category")
    category_revenue = (
        filtered.groupby("category")["total"]
        .sum()
        .sort_values(ascending=True)
        .reset_index()
    )
    category_revenue.columns = ["Category", "Revenue"]
    if not category_revenue.empty:
        st.bar_chart(category_revenue.set_index("Category"))
    else:
        st.info("No data for the selected filters.")

# --- Charts Row 2 ---
chart_col3, chart_col4 = st.columns(2)

with chart_col3:
    st.subheader("🏆 Top 10 Products by Revenue")
    top_products = (
        filtered.groupby("product")["total"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )
    top_products.columns = ["Product", "Revenue"]
    if not top_products.empty:
        st.bar_chart(top_products.set_index("Product"))
    else:
        st.info("No data for the selected filters.")

with chart_col4:
    st.subheader("🌍 Orders by Region")
    region_orders = (
        filtered.groupby("region")["order_id"]
        .count()
        .reset_index()
    )
    region_orders.columns = ["Region", "Orders"]
    if not region_orders.empty:
        st.bar_chart(region_orders.set_index("Region"))
    else:
        st.info("No data for the selected filters.")

# --- AI Insights Section ---
st.divider()
st.subheader("🤖 AI-Powered Insights")
st.markdown("Click the button below to get Claude's analysis of your current filtered data.")


def build_data_summary(data):
    """Create a concise text summary of the filtered data for Claude."""
    if len(data) == 0:
        return "No data available for the selected filters."

    total_rev = data["total"].sum()
    avg_order = data["total"].mean()
    num_orders = len(data)
    num_customers = data["customer_id"].nunique()

    top_prods = (
        data.groupby("product")["total"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    cat_rev = data.groupby("category")["total"].sum().sort_values(ascending=False)
    region_rev = data.groupby("region")["total"].sum().sort_values(ascending=False)
    monthly = data.groupby(data["order_date"].dt.to_period("M").astype(str))["total"].sum()

    summary = f"""
E-COMMERCE DATA SUMMARY
========================
Period: {data['order_date'].min().strftime('%Y-%m-%d')} to {data['order_date'].max().strftime('%Y-%m-%d')}
Total Revenue: ${total_rev:,.2f}
Total Orders: {num_orders:,}
Average Order Value: ${avg_order:,.2f}
Unique Customers: {num_customers:,}

TOP 5 PRODUCTS BY REVENUE:
{top_prods.to_string()}

REVENUE BY CATEGORY:
{cat_rev.to_string()}

REVENUE BY REGION:
{region_rev.to_string()}

MONTHLY REVENUE TREND:
{monthly.to_string()}
"""
    return summary


if st.button("✨ Generate AI Insights", type="primary", use_container_width=True):
    if len(filtered) == 0:
        st.warning("No data to analyze. Adjust your filters and try again.")
    else:
        data_summary = build_data_summary(filtered)

        with st.spinner("Claude is analyzing your data..."):
            try:
                client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

                message = client.messages.create(
                    model="claude-sonnet-4-20250514",
                    max_tokens=1024,
                    messages=[
                        {
                            "role": "user",
                            "content": f"""You are a senior e-commerce data analyst. 
Analyze the following sales data summary and provide actionable business insights.

Structure your response as:
1. **Key Findings** (3-4 bullet points on what stands out)
2. **Trends & Patterns** (what the monthly data reveals)
3. **Recommendations** (2-3 specific, actionable suggestions)

Keep it concise and professional. Use specific numbers from the data.

{data_summary}""",
                        }
                    ],
                )

                st.markdown(message.content[0].text)

            except anthropic.AuthenticationError:
                st.error("Invalid API key. Please check your `.streamlit/secrets.toml` file.")
            except Exception as e:
                st.error(f"Error: {str(e)}")

# --- Raw Data ---
st.divider()
with st.expander("📋 View Raw Data"):
    st.dataframe(filtered, use_container_width=True)
    st.caption(f"Showing {len(filtered)} of {len(df)} total orders")