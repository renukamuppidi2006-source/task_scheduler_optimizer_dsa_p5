import csv
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from task import Task
from scheduler import Scheduler
from metrics import calculate_metrics
from ai_insights import generate_insights
from report_generator import generate_pdf

# ----------------------------
# PAGE CONFIG
# ----------------------------

st.set_page_config(
    page_title="Task Scheduler Optimization",
    page_icon="⚡",
    layout="wide"
)

st.sidebar.title("⚡ Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Dashboard",
        "Analytics",
        "Reports"
    ]
)

with st.sidebar.form("add_task"):

    name = st.text_input("Task Name")
    priority = st.number_input("Priority", 1, 10)
    deadline = st.number_input("Deadline")
    duration = st.number_input("Duration")
    profit = st.number_input("Profit")

    submit = st.form_submit_button("Add Task")

# ----------------------------
# LOAD TASKS
# ----------------------------

def load_tasks():

    tasks = []

    with open("data/tasks.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            tasks.append(
                Task(
                    row["task_id"],
                    row["task_name"],
                    row["priority"],
                    row["deadline"],
                    row["duration"],
                    row["profit"]
                )
            )

    return tasks

# ----------------------------
# RUN SCHEDULER
# ----------------------------

tasks_data = load_tasks()

scheduler = Scheduler(tasks_data)

completed, missed, profit = scheduler.optimize()

insights = generate_insights(
    completed,
    missed
)
stats = calculate_metrics(
    completed,
    missed,
    profit
)


# ----------------------------
# DATAFRAME
# ----------------------------

chart_data = []

for task, start, end in completed:

    chart_data.append({
        "Task": task.task_name,
        "Priority": task.priority,
        "Profit": task.profit,
        "Start": start,
        "End": end,
        "Status": "Completed"
    })

for task in missed:

    chart_data.append({
        "Task": task.task_name,
        "Priority": task.priority,
        "Profit": task.profit,
        "Start": 0,
        "End": 0,
        "Status": "Missed"
    })

df = pd.DataFrame(chart_data)

# ----------------------------
# CSS
# ----------------------------

st.markdown("""
<style>

.stApp{
background: linear-gradient(
135deg,
#020617,
#0f172a,
#1e293b
);
color:white;
}

.metric-card{
background: rgba(255,255,255,0.08);
padding:20px;
border-radius:20px;
text-align:center;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# TITLE
# ----------------------------

st.title("⚡ Task Scheduler Optimization Dashboard")

st.markdown("""
### 🚀 AI-Powered Task Scheduler & Resource Optimization Platform

Optimize resources, improve deadlines, and maximize profit using DSA algorithms.
""")

# ----------------------------
# KPI CARDS
# ----------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Tasks",
        stats["total_tasks"]
    )

with col2:
    st.metric(
        "Completed",
        stats["completed_tasks"]
    )

with col3:
    st.metric(
        "Missed",
        stats["missed_tasks"]
    )

with col4:
    st.metric(
        "Profit",
        stats["profit"]
    )

st.markdown("---")

# ----------------------------
# CHARTS
# ----------------------------

col1, col2 = st.columns(2)

with col1:

    fig = px.pie(
        df,
        names="Task",
        values="Priority",
        title="Priority Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig = px.bar(
        df,
        x="Task",
        y="Profit",
        color="Status",
        title="Profit Analysis"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ----------------------------
# TASK TABLE
# ----------------------------

st.subheader("📋 Scheduled Tasks")

st.dataframe(
    df,
    use_container_width=True
)

# ----------------------------
# COMPLETION GAUGE
# ----------------------------

st.subheader("🎯 Completion Rate")

fig = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=stats["completion_rate"],
        title={"text": "Completion %"},
        gauge={
            "axis": {
                "range": [0, 100]
            }
        }
    )
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.subheader("📅 Project Timeline")

timeline_df = df.copy()

timeline_df["Start"] = (
    pd.to_datetime("2026-01-01")
    + pd.to_timedelta(
        timeline_df["Start"],
        unit="D"
    )
)

timeline_df["Finish"] = (
    pd.to_datetime("2026-01-01")
    + pd.to_timedelta(
        timeline_df["End"],
        unit="D"
    )
)

fig = px.timeline(
    timeline_df,
    x_start="Start",
    x_end="Finish",
    y="Task",
    color="Status"
)

fig.update_yaxes(
    autorange="reversed"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.subheader("👨‍💻 Resource Utilization")

col1,col2,col3 = st.columns(3)

with col1:
    st.metric("Developer A", "90%")
    st.progress(90)

with col2:
    st.metric("Developer B", "75%")
    st.progress(75)

with col3:
    st.metric("QA Team", "60%")
    st.progress(60)

# ----------------------------
# AI INSIGHTS
# ----------------------------

st.subheader("🤖 AI Insights")

for insight in insights:
    st.info(insight)

if stats["missed_tasks"] > 0:

    st.warning(
        f"{stats['missed_tasks']} tasks missed deadlines."
    )

else:

    st.success(
        "All tasks completed successfully."
    )

# ----------------------------
# DOWNLOAD REPORT
# ----------------------------

st.download_button(
    "📥 Download CSV Report",
    df.to_csv(index=False),
    file_name="schedule_report.csv",
    mime="text/csv"
)

if st.button(
    "📄 Generate PDF Report"
):

    generate_pdf(
        completed,
        missed,
        profit
    )

    st.success(
        "PDF Report Generated!"
    )
