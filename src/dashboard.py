import os
import streamlit as st
import pandas as pd
import plotly.express as px
import boto3
from botocore.exceptions import BotoCoreError, ClientError, ProfileNotFound

# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================
st.set_page_config(
    page_title="EduAnalytics Pro | Geethanjali College",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================================================
# 2. AWS CONFIGURATION
# ==========================================================
BUCKET_NAME = os.getenv("AWS_S3_BUCKET", "academic-analytics-demo-unique123")
AWS_PROFILE = os.getenv("AWS_PROFILE", "academic-analytics")
AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")

STUDENT_FILE = "data/validated_students.csv"
SUPPORT_FILE = "reports/student_support_tiers.csv"

REQUIRED_STUDENT_COLUMNS = [
    "student_id",
    "department",
    "year_of_study",
    "risk_level",
    "attendance_pct",
    "assessment_avg_pct",
    "assignment_completion_pct",
]


@st.cache_resource
def get_s3_client():
    """Create an S3 client using a local profile or the default AWS credential chain."""
    try:
        # Use an explicitly configured profile when available.
        if AWS_PROFILE:
            try:
                session = boto3.Session(
                    profile_name=AWS_PROFILE,
                    region_name=AWS_REGION,
                )
                return session.client("s3")
            except ProfileNotFound:
                # On hosted deployments, credentials usually come from IAM/environment.
                pass

        return boto3.Session(region_name=AWS_REGION).client("s3")
    except (BotoCoreError, Exception) as exc:
        raise RuntimeError(f"Could not create the AWS S3 client: {exc}") from exc


@st.cache_data(ttl=300, show_spinner=False)
def load_s3_csv(file_key):
    """Download a CSV file from S3 and return it as a DataFrame."""
    s3 = get_s3_client()
    response = s3.get_object(Bucket=BUCKET_NAME, Key=file_key)
    return pd.read_csv(response["Body"])


def validate_student_data(data):
    missing = [col for col in REQUIRED_STUDENT_COLUMNS if col not in data.columns]
    if missing:
        raise ValueError(
            "The student CSV is missing required columns: " + ", ".join(missing)
        )

    for col in [
        "attendance_pct",
        "assessment_avg_pct",
        "assignment_completion_pct",
    ]:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    # Keep year values as clean strings. This avoids pandas-version
    # compatibility issues with errors="ignore" and supports labels
    # such as "1", "First Year", or "Second Year".
    data["year_of_study"] = (
        data["year_of_study"].astype("string").str.strip()
    )
    data["risk_level"] = data["risk_level"].astype(str).str.strip().str.title()
    return data


# ==========================================================
# 3. LOAD PROJECT DATA
# ==========================================================
try:
    with st.spinner("Connecting to AWS S3 and loading academic data..."):
        df = load_s3_csv(STUDENT_FILE)
        df = validate_student_data(df)

        try:
            support_df = load_s3_csv(SUPPORT_FILE)
            support_error = None
        except (ClientError, BotoCoreError, Exception) as exc:
            support_df = pd.DataFrame()
            support_error = str(exc)

    aws_status = True

except Exception as error:
    aws_status = False
    st.error("Unable to load the student data from AWS S3.")
    st.exception(error)
    st.info(
        "Check the bucket name, object key, AWS region, and AWS credentials. "
        "For local execution, configure the AWS profile. For cloud deployment, "
        "use an IAM role or environment-based credentials."
    )
    st.stop()


# ==========================================================
# 4. CUSTOM CSS
# ==========================================================
st.markdown(
    """
    <style>
    .stApp {
        background-color: #F4F6FC;
        color: #172554;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1450px;
    }

    [data-testid="stSidebar"] {
        background-color: #172554;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: white !important;
    }

    .hero {
        background: linear-gradient(120deg, #172554, #3730A3, #6D28D9);
        padding: 32px;
        border-radius: 18px;
        color: white;
        margin-bottom: 20px;
        box-shadow: 0 8px 25px rgba(55, 48, 163, 0.15);
    }

    .hero h1 {
        color: white !important;
        font-size: 34px;
        font-weight: 800;
        margin: 0 0 8px 0;
    }

    .hero p {
        color: #E0E7FF !important;
        font-size: 15px;
        margin: 0;
    }

    .section-heading {
        font-size: 22px;
        font-weight: 800;
        color: #172554;
        margin-top: 20px;
        margin-bottom: 18px;
    }

    [data-testid="stMetric"] {
        background: #FFFFFF;
        padding: 22px;
        border-radius: 16px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 5px 18px rgba(30, 41, 59, 0.05);
        min-height: 125px;
    }

    [data-testid="stMetricLabel"] {
        color: #64748B !important;
        font-size: 14px;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #172554 !important;
        font-size: 30px;
        font-weight: 800;
    }

    div[data-testid="stPlotlyChart"] {
        background: white;
        padding: 12px;
        border-radius: 15px;
        border: 1px solid #E5EAF4;
        box-shadow: 0 4px 15px rgba(30, 41, 59, 0.04);
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: white;
        padding: 10px;
        border-radius: 12px;
    }

    .stTabs [data-baseweb="tab"] {
        color: #475569;
        font-weight: 600;
    }

    .stTabs [aria-selected="true"] {
        color: #4F46E5 !important;
    }

    .stButton button,
    .stDownloadButton button {
        background: #4F46E5;
        color: white !important;
        border: none;
        border-radius: 9px;
        font-weight: 600;
        padding: 9px 17px;
    }

    .stButton button:hover,
    .stDownloadButton button:hover {
        background: #3730A3;
        color: white !important;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #E5EAF4;
        border-radius: 12px;
        overflow: hidden;
    }

    .footer {
        text-align: center;
        color: #64748B;
        font-size: 12px;
        padding: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==========================================================
# 5. HEADER
# ==========================================================
st.markdown(
    """
    <div class="hero">
        <h1>🎓 GEETHANJALI COLLEGE OF ENGINEERING AND TECHNOLOGY</h1>
        <p>Smart Academic Performance &amp; Early Intervention Intelligence</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# IMPORTANT:
# Use Streamlit's native status message instead of putting the status
# inside custom HTML. This prevents the literal <div> markup appearing.
if aws_status:
    st.success("● AWS S3 CONNECTED", icon="☁️")


# ==========================================================
# 6. GLOBAL FILTERS
# ==========================================================
filter_col1, filter_col2, filter_col3, filter_col4 = st.columns([2, 2, 2, 1])

with filter_col1:
    department_values = sorted(
        df["department"].dropna().astype(str).unique().tolist()
    )
    department_options = ["All Departments"] + department_values
    selected_department = st.selectbox("Department", department_options)

with filter_col2:
    year_values = df["year_of_study"].dropna().unique().tolist()

    # Sort numeric year labels numerically, then other labels alphabetically.
    def year_sort_key(value):
        value = str(value).strip()
        try:
            return (0, float(value))
        except ValueError:
            return (1, value.casefold())

    year_values = sorted(year_values, key=year_sort_key)
    year_options = ["All Years"] + year_values
    selected_year = st.selectbox(
        "Year of Study",
        year_options,
    )

with filter_col3:
    risk_options = ["All Risks", "Low", "Medium", "High"]
    selected_risk = st.selectbox("Risk Category", risk_options)

with filter_col4:
    st.write("")
    if st.button("🔄 Refresh Data", use_container_width=True):
        st.cache_data.clear()
        st.rerun()


# ==========================================================
# 7. APPLY FILTERS
# ==========================================================
filtered_df = df.copy()

if selected_department != "All Departments":
    filtered_df = filtered_df[
        filtered_df["department"].astype(str) == selected_department
    ]

if selected_year != "All Years":
    filtered_df = filtered_df[
        filtered_df["year_of_study"].astype("string").str.strip()
        == str(selected_year).strip()
    ]

if selected_risk != "All Risks":
    filtered_df = filtered_df[
        filtered_df["risk_level"] == selected_risk
    ]


# ==========================================================
# 8. KPI CALCULATIONS
# ==========================================================
total_students = len(filtered_df)

avg_attendance = (
    filtered_df["attendance_pct"].mean() if total_students else 0
)
avg_assessment = (
    filtered_df["assessment_avg_pct"].mean() if total_students else 0
)
high_risk = int((filtered_df["risk_level"] == "High").sum())


# ==========================================================
# 9. PERFORMANCE OVERVIEW
# ==========================================================
st.markdown(
    '<div class="section-heading">📊 Performance Overview</div>',
    unsafe_allow_html=True,
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("🎓 Total Students", f"{total_students:,}")
col2.metric("📅 Average Attendance", f"{avg_attendance:.2f}%")
col3.metric("📈 Average Assessment", f"{avg_assessment:.2f}%")
col4.metric("⚠️ High Risk Students", f"{high_risk:,}")


# ==========================================================
# 10. MAIN NAVIGATION
# ==========================================================
st.markdown("---")

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "📊 Overview",
        "👨‍🎓 Students",
        "🏢 Departments",
        "🤝 Support Management",
    ]
)


# ==========================================================
# 11. OVERVIEW TAB
# ==========================================================
with tab1:
    st.markdown(
        '<div class="section-heading">Academic Intelligence Overview</div>',
        unsafe_allow_html=True,
    )

    if filtered_df.empty:
        st.warning("No records available for the selected filters.")
    else:
        left, right = st.columns(2)

        with left:
            st.markdown("### Risk Distribution")
            risk_data = (
                filtered_df["risk_level"]
                .value_counts()
                .reindex(["Low", "Medium", "High"], fill_value=0)
                .rename_axis("Risk Level")
                .reset_index(name="Students")
            )

            fig = px.pie(
                risk_data,
                names="Risk Level",
                values="Students",
                hole=0.65,
                color="Risk Level",
                color_discrete_map={
                    "Low": "#2563EB",
                    "Medium": "#F59E0B",
                    "High": "#EF4444",
                },
            )
            fig.update_traces(
                textposition="inside",
                textinfo="percent+label",
            )
            fig.update_layout(
                template="plotly_white",
                height=380,
                margin=dict(t=20, b=20, l=10, r=10),
                legend_title_text="",
            )
            st.plotly_chart(fig, use_container_width=True)

        with right:
            st.markdown("### Department Performance")
            dept_data = (
                filtered_df.groupby("department")[
                    ["attendance_pct", "assessment_avg_pct"]
                ]
                .mean()
                .reset_index()
                .melt(
                    id_vars="department",
                    var_name="Metric",
                    value_name="Average",
                )
            )
            dept_data["Metric"] = dept_data["Metric"].map(
                {
                    "attendance_pct": "Attendance",
                    "assessment_avg_pct": "Assessment",
                }
            )

            fig2 = px.bar(
                dept_data,
                x="department",
                y="Average",
                color="Metric",
                barmode="group",
                color_discrete_map={
                    "Attendance": "#2563EB",
                    "Assessment": "#8B5CF6",
                },
            )
            fig2.update_layout(
                template="plotly_white",
                height=380,
                yaxis_title="Average Percentage",
                xaxis_title="Department",
                legend_title_text="",
            )
            st.plotly_chart(fig2, use_container_width=True)

        st.markdown("### Academic Engagement Indicators")
        engagement_cols = [
            "attendance_pct",
            "assessment_avg_pct",
            "assignment_completion_pct",
        ]
        engagement_data = (
            filtered_df[engagement_cols]
            .mean()
            .rename_axis("Indicator")
            .reset_index(name="Average")
        )
        engagement_data["Indicator"] = engagement_data["Indicator"].map(
            {
                "attendance_pct": "Attendance",
                "assessment_avg_pct": "Assessment",
                "assignment_completion_pct": "Assignment Completion",
            }
        )

        fig3 = px.bar(
            engagement_data,
            x="Indicator",
            y="Average",
            text_auto=".1f",
            color="Indicator",
            color_discrete_sequence=["#2563EB", "#7C3AED", "#0D9488"],
        )
        fig3.update_layout(
            template="plotly_white",
            showlegend=False,
            height=330,
            yaxis_title="Average Percentage",
            xaxis_title="",
        )
        st.plotly_chart(fig3, use_container_width=True)


# ==========================================================
# 12. STUDENT ANALYTICS TAB
# ==========================================================
with tab2:
    st.markdown(
        '<div class="section-heading">Student Performance Explorer</div>',
        unsafe_allow_html=True,
    )

    search_id = st.text_input(
        "🔍 Search Student ID",
        placeholder="Enter student ID...",
    )

    student_data = filtered_df.copy()
    if search_id:
        student_data = student_data[
            student_data["student_id"]
            .astype(str)
            .str.contains(search_id, case=False, na=False)
        ]

    st.caption(f"{len(student_data)} student records found")
    st.dataframe(
        student_data,
        use_container_width=True,
        hide_index=True,
    )

    st.download_button(
        "⬇️ Download Student Records",
        data=student_data.to_csv(index=False).encode("utf-8"),
        file_name="student_analytics.csv",
        mime="text/csv",
    )

    if not student_data.empty:
        st.markdown("### Individual Student Analysis")

        student_ids = student_data["student_id"].astype(str).tolist()
        selected_student = st.selectbox(
            "Choose a student",
            student_ids,
            key="individual_student",
        )

        student = student_data[
            student_data["student_id"].astype(str) == selected_student
        ].iloc[0]

        a, b, c = st.columns(3)
        a.metric("Attendance", f'{student["attendance_pct"]:.1f}%')
        b.metric("Assessment", f'{student["assessment_avg_pct"]:.1f}%')
        c.metric("Risk Level", student["risk_level"])

        performance_metrics = pd.DataFrame(
            {
                "Indicator": [
                    "Attendance",
                    "Assessment",
                    "Assignment Completion",
                ],
                "Percentage": [
                    student["attendance_pct"],
                    student["assessment_avg_pct"],
                    student["assignment_completion_pct"],
                ],
            }
        )

        fig4 = px.bar(
            performance_metrics,
            x="Indicator",
            y="Percentage",
            color="Indicator",
            text_auto=".1f",
            color_discrete_sequence=["#2563EB", "#8B5CF6", "#0D9488"],
        )
        fig4.update_layout(
            template="plotly_white",
            height=320,
            showlegend=False,
            yaxis_title="Percentage",
        )
        st.plotly_chart(fig4, use_container_width=True)


# ==========================================================
# 13. DEPARTMENT ANALYTICS TAB
# ==========================================================
with tab3:
    st.markdown(
        '<div class="section-heading">Department Intelligence</div>',
        unsafe_allow_html=True,
    )

    if filtered_df.empty:
        st.warning("No department records available.")
    else:
        dept_summary = (
            filtered_df.groupby("department")
            .agg(
                Total_Students=("student_id", "count"),
                Average_Attendance=("attendance_pct", "mean"),
                Average_Assessment=("assessment_avg_pct", "mean"),
                Average_Assignment=("assignment_completion_pct", "mean"),
            )
            .reset_index()
        )

        st.dataframe(
            dept_summary.round(2),
            use_container_width=True,
            hide_index=True,
        )

        fig5 = px.bar(
            dept_summary,
            x="department",
            y=["Average_Attendance", "Average_Assessment"],
            barmode="group",
            color_discrete_sequence=["#2563EB", "#8B5CF6"],
            title="Department-wise Academic Comparison",
        )
        fig5.update_layout(
            template="plotly_white",
            height=400,
            yaxis_title="Percentage",
            legend_title_text="",
        )
        st.plotly_chart(fig5, use_container_width=True)

        st.download_button(
            "⬇️ Download Department Report",
            data=dept_summary.to_csv(index=False).encode("utf-8"),
            file_name="department_report.csv",
            mime="text/csv",
        )


# ==========================================================
# 14. SUPPORT MANAGEMENT TAB
# ==========================================================
with tab4:
    st.markdown(
        '<div class="section-heading">Student Support Management</div>',
        unsafe_allow_html=True,
    )

    if support_error:
        st.warning(
            "Student data loaded successfully, but the support report could "
            "not be loaded from S3."
        )
        st.code(support_error)
    elif support_df.empty:
        st.info("The support report is empty or contains no records.")
    else:
        display_support = support_df.copy()

        if "student_id" in display_support.columns:
            visible_student_ids = filtered_df["student_id"].astype(str)
            display_support = display_support[
                display_support["student_id"].astype(str).isin(
                    visible_student_ids
                )
            ]

        st.caption(f"{len(display_support)} support records found")
        st.dataframe(
            display_support,
            use_container_width=True,
            hide_index=True,
        )

        st.download_button(
            "⬇️ Download Support Report",
            data=display_support.to_csv(index=False).encode("utf-8"),
            file_name="student_support_report.csv",
            mime="text/csv",
        )


# ==========================================================
# 15. FOOTER
# ==========================================================
st.markdown("---")
st.markdown(
    """
    <div class="footer">
        <b>🎓 GEETHANJALI COLLEGE OF ENGINEERING AND TECHNOLOGY</b><br><br>
        Privacy-Preserving Academic Performance
        &amp; Early-Intervention Analytics<br><br>
        Powered by Python • Streamlit • Machine Learning • AWS S3<br><br>
        Educational demonstration using synthetic student data.
    </div>
    """,
    unsafe_allow_html=True,
)
