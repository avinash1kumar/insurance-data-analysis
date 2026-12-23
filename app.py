
import streamlit as st
import pandas as pd
import plotly.express as px


# Chart colour palette
COLORS = {
    "Yes": "#E76F51",
    "No": "#2A9D8F",
    "Male": "#457B9D",
    "Female": "#E9A3B8",
    "Diabetic": "#E76F51",
    "Non-Diabetic": "#2A9D8F"
}


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Insurance Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# 2. LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv("cleaned_insurance_data.csv")


df = load_data()


# ==========================================
# 3. DASHBOARD HEADER
# ==========================================

st.title("📊 Health Insurance Analytics Dashboard")

st.markdown(
    """
    Explore health insurance claims based on customer demographics,
    health conditions, smoking habits, and other factors.

    Use the sidebar filters to interact with the data.
    """
)

st.divider()


# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🔍 Dashboard Filters")

st.sidebar.subheader("Filter Insurance Data")

selected_region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + sorted(df["region"].dropna().unique().tolist())
)

selected_smoker = st.sidebar.selectbox(
    "Smoking Status",
    ["All"] + sorted(df["smoker"].dropna().unique().tolist())
)


# Apply filters

filtered_df = df.copy()

if filtered_df.empty:

    st.warning(
        "No records found for the selected filters. "
        "Please change your filter selection."
    )

    st.stop()

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["region"] == selected_region
    ]

if selected_smoker != "All":
    filtered_df = filtered_df[
        filtered_df["smoker"] == selected_smoker
    ]


st.sidebar.divider()

st.sidebar.write(
    f"**Showing {len(filtered_df):,} of {len(df):,} records**"
)

st.sidebar.divider()

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.sidebar.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name="filtered_insurance_data.csv",
    mime="text/csv"
)

# ==========================================
# 5. KEY PERFORMANCE INDICATORS
# ==========================================

st.subheader("Key Performance Indicators")

total_claims = filtered_df["claim"].sum()
average_claim = filtered_df["claim"].mean()
highest_claim = filtered_df["claim"].max()
total_customers = len(filtered_df)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Claims",
    f"₹{total_claims:,.0f}"
)

col2.metric(
    "Average Claim",
    f"₹{average_claim:,.0f}"
)

col3.metric(
    "Highest Claim",
    f"₹{highest_claim:,.0f}"
)

col4.metric(
    "Total Customers",
    f"{total_customers:,}"
)


st.divider()


# ==========================================
# 6. DASHBOARD TABS
# ==========================================

tab1, tab2, tab3 = st.tabs([
    "📊 Overview",
    "👥 Customer Analysis",
    "🏥 Health Analysis"
])


# ==========================================
# TAB 1: OVERVIEW
# ==========================================

with tab1:

    st.header("Insurance Claims Overview")

    # Dataset overview

    st.subheader("Dataset Overview")

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Records",
        f"{len(filtered_df):,}"
    )

    col2.metric(
        "Total Columns",
        filtered_df.shape[1]
    )


    # Dataset preview

    st.subheader("Dataset Preview")

    option = st.radio(
        "Select the method",
        ["Starting", "Last", "Random"],
        horizontal=True
    )

    if option == "Starting":

        st.dataframe(
            filtered_df.head(10),
            use_container_width=True
        )

    elif option == "Last":

        st.dataframe(
            filtered_df.tail(10),
            use_container_width=True
        )

    else:

        st.dataframe(
            filtered_df.sample(min(10, len(filtered_df))),
            use_container_width=True
        )


    st.divider()


    # Total claims by region

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Total Claims by Region")

        region_claims = (
            filtered_df.groupby("region", as_index=False)["claim"]
            .sum()
            .sort_values("claim", ascending=False)
        )

        fig = px.bar(
            region_claims,
            x="region",
            y="claim",
            title="Total Insurance Claims by Region",
            text_auto=",.0f",
            labels={
                "region": "Region",
                "claim": "Total Claim Amount (₹)"
            }
        )
        
        fig.update_layout(
        template="plotly_white",
        title_x=0.02,
        margin=dict(l=20, r=20, t=60, b=20)
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={
                "displayModeBar": True,
                "displaylogo": False,
                "scrollZoom": True
            }
        )


    # Average claims by region

    with col2:

        st.subheader("Average Claim by Region")

        avg_region_claims = (
            filtered_df.groupby("region", as_index=False)["claim"]
            .mean()
            .sort_values("claim", ascending=False)
        )

        fig = px.bar(
            avg_region_claims,
            x="region",
            y="claim",
            title="Average Insurance Claim by Region",
            text_auto=",.0f",
            labels={
                "region": "Region",
                "claim": "Average Claim Amount (₹)"
            }
        )

        fig.update_traces(
            hovertemplate=
            "Region: %{x}<br>" +
            "Average Claim: ₹%{y:,.2f}" +
            "<extra></extra>"
        )
        
        fig.update_layout(
        template="plotly_white",
        title_x=0.02,
        margin=dict(l=20, r=20, t=60, b=20)
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={
                "displayModeBar": True,
                "displaylogo": False,
                "scrollZoom": True
            }
        )


    st.divider()


    # Smoker vs non-smoker claims

    st.subheader("Smoker vs Non-Smoker Claims")

    smoker_non_smoker_claim = (
        filtered_df.groupby("smoker", as_index=False)["claim"]
        .sum()
        .sort_values("claim", ascending=False)
    )

    fig = px.bar(
        smoker_non_smoker_claim,
        x="smoker",
        y="claim",
        title="Total Claim Amount: Smokers vs Non-Smokers",
        text_auto=",.0f",
        color="smoker",
        color_discrete_map=COLORS,
        labels={
            "smoker": "Smoking Status",
            "claim": "Total Claim Amount (₹)"
        }
    )
    
    fig.update_layout(
    template="plotly_white",
    title_x=0.02,
    margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "scrollZoom": True
        }
    )


    # Claim distribution

    st.subheader("Claim Amount Distribution")

    fig = px.histogram(
        filtered_df,
        x="claim",
        nbins=30,
        title="Distribution of Insurance Claim Amounts",
        labels={
            "claim": "Claim Amount (₹)",
            "count": "Number of Customers"
        }
    )

    fig.update_layout(
        xaxis_title="Claim Amount (₹)",
        yaxis_title="Number of Customers"
    )
    
    fig.update_layout(
    template="plotly_white",
    title_x=0.02,
    margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "scrollZoom": True
        }
    )


# ==========================================
# TAB 2: CUSTOMER ANALYSIS
# ==========================================

with tab2:

    st.header("Customer Demographic Analysis")


    # Average claim by age

    st.subheader("Average Claim Amount by Age")

    age_claim = (
        filtered_df.groupby("age", as_index=False)["claim"]
        .mean()
        .sort_values("age")
    )

    fig = px.bar(
        age_claim,
        x="age",
        y="claim",
        title="Average Insurance Claim by Age",
        labels={
            "age": "Age",
            "claim": "Average Claim Amount (₹)"
        },
        text_auto=",.0f"
    )

    fig.update_traces(
        hovertemplate=
        "Age: %{x}<br>" +
        "Average Claim: ₹%{y:,.2f}" +
        "<extra></extra>"
    )
    
    fig.update_layout(
    template="plotly_white",
    title_x=0.02,
    margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "scrollZoom": True
        }
    )


    st.divider()


    # Average claim by gender

    st.subheader("Average Claim Amount by Gender")

    gender_claim = (
        filtered_df.groupby("gender", as_index=False)["claim"]
        .mean()
        .sort_values("claim", ascending=False)
    )

    fig = px.bar(
        gender_claim,
        x="gender",
        y="claim",
        color="gender",
        color_discrete_map=COLORS,
        title="Average Insurance Claim by Gender",
        text_auto=",.0f",
        labels={
            "gender": "Gender",
            "claim": "Average Claim Amount (₹)"
        }
    )

    fig.update_traces(
        hovertemplate=
        "Gender: %{x}<br>" +
        "Average Claim: ₹%{y:,.2f}" +
        "<extra></extra>"
    )
    
    fig.update_layout(
    template="plotly_white",
    title_x=0.02,
    margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "scrollZoom": True
        }
    )


    st.divider()


    # Average claim by diabetic status

    st.subheader("Average Claim Amount by Diabetic Status")

    diabetic_claim = (
        filtered_df.groupby("diabetic", as_index=False)["claim"]
        .mean()
        .sort_values("claim", ascending=False)
    )

    fig = px.bar(
        diabetic_claim,
        x="diabetic",
        y="claim",
        color="diabetic",
        color_discrete_map=COLORS,
        title="Average Insurance Claim: Diabetic vs Non-Diabetic",
        text_auto=",.0f",
        labels={
            "diabetic": "Diabetic Status",
            "claim": "Average Claim Amount (₹)"
        }
    )

    fig.update_traces(
        hovertemplate=
        "Diabetic Status: %{x}<br>" +
        "Average Claim: ₹%{y:,.2f}" +
        "<extra></extra>"
    )
    
    fig.update_layout(
    template="plotly_white",
    title_x=0.02,
    margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "scrollZoom": True
        }
    )


# ==========================================
# TAB 3: HEALTH ANALYSIS
# ==========================================

with tab3:

    st.header("Health Condition Analysis")


    # BMI vs claim

    st.subheader("BMI vs Claim Amount")

    fig = px.scatter(
        filtered_df,
        x="bmi",
        y="claim",
        color="smoker",
        color_discrete_map=COLORS,
        title="BMI vs Insurance Claim Amount",
        labels={
            "bmi": "BMI",
            "claim": "Claim Amount (₹)",
            "smoker": "Smoking Status"
        },
        hover_data=["age", "region"]
    )

    fig.update_traces(
        marker=dict(
            size=8,
            opacity=0.7
        ),
        hovertemplate=
        "BMI: %{x}<br>" +
        "Claim: ₹%{y:,.2f}<br>" +
        "<extra></extra>"
    )
    
    fig.update_layout(
    template="plotly_white",
    title_x=0.02,
    margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "scrollZoom": True
            }
    )


    st.divider()


    # Blood pressure vs claim

    st.subheader("Blood Pressure vs Claim Amount")

    fig = px.scatter(
        filtered_df,
        x="bloodpressure",
        y="claim",
        color="smoker",
        title="Blood Pressure vs Insurance Claim Amount",
        labels={
            "bloodpressure": "Blood Pressure",
            "claim": "Claim Amount (₹)",
            "smoker": "Smoking Status"
        },
        hover_data=["age", "bmi", "region"]
    )

    fig.update_traces(
        marker=dict(
            size=8,
            opacity=0.7
        )
    )

    fig.update_layout(
        xaxis_title="Blood Pressure",
        yaxis_title="Claim Amount (₹)"
    )

    st.plotly_chart(
    fig,
    use_container_width=True,
    config={
        "displayModeBar": True,
        "displaylogo": False,
        "scrollZoom": True
        }
    )


# ==========================================
# 7. FOOTER
# ==========================================

st.divider()

st.caption(
    "Health Insurance Analytics Dashboard | "
    "Built using Python, Pandas, Streamlit and Plotly"
)
