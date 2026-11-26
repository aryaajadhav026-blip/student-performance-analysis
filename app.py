
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# Load Data
df = pd.read_csv("data/students.csv")

# Calculate Average
df["Average"] = (
    df["math_score"] +
    df["science_score"] +
    df["english_score"]
) / 3

# Performance Category
def get_category(avg):
    if avg >= 75:
        return "Excellent"
    elif avg >= 50:
        return "Good"
    return "Needs Improvement"

df["Performance"] = df["Average"].apply(get_category)

# Sidebar
st.sidebar.title("🎓 Student Analytics")
st.sidebar.write("Dashboard Navigation")

page = st.sidebar.radio(
    "Choose Section",
    ["Overview", "Student Details", "Performance Analysis"]
)

# Main Heading
st.title("🎓 Student Performance Dashboard")
st.caption("Academic Performance Analysis System")

st.divider()

# Overview Page
if page == "Overview":

    st.header("📊 Class Overview")

    col1, col2, col3 = st.columns(3)

    topper = df.loc[df["Average"].idxmax(), "name"]

    col1.metric("Total Students", len(df))
    col2.metric("Class Average", round(df["Average"].mean(), 2))
    col3.metric("Class Topper", topper)

    st.subheader("📚 Subject-wise Average Marks")

    subject_avg = df[
        ["math_score", "science_score", "english_score"]
    ].mean()

    st.bar_chart(subject_avg)

    st.subheader("📈 Study Hours vs Average Marks")

    st.scatter_chart(
        df,
        x="study_hours",
        y="Average"
    )

# Student Details Page
elif page == "Student Details":

    st.header("👨‍🎓 Student Details")

    selected_student = st.selectbox(
        "Select Student",
        df["name"]
    )

    student = df[df["name"] == selected_student]

    st.dataframe(student, use_container_width=True)

    st.subheader("Subject Marks")

    marks = student[
        ["math_score", "science_score", "english_score"]
    ]

    st.bar_chart(marks.T)

# Performance Analysis Page
elif page == "Performance Analysis":

    st.header("📊 Performance Distribution")

    performance = df["Performance"].value_counts()

    st.bar_chart(performance)

    st.subheader("Performance Summary")

    st.dataframe(performance)

    st.subheader("All Student Records")

    st.dataframe(df, use_container_width=True)
