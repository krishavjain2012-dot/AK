import streamlit as st
from datetime import datetime
from html import escape

# =====================================================
# FixMySchool App
# Multi-page version in one Python file
# Run with: streamlit run fixmyschool.py
# =====================================================

# -----------------------------
# Page setup
# -----------------------------
st.set_page_config(
    page_title="FixMySchool",
    page_icon="🏫",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eef4ff 0%, #f8fbff 45%, #ffffff 100%);
}

.hero-box {
    background: linear-gradient(135deg, #2563eb 0%, #4f46e5 50%, #111827 100%);
    padding: 35px;
    border-radius: 28px;
    color: white;
    box-shadow: 0 20px 45px rgba(37, 99, 235, 0.25);
    margin-bottom: 25px;
}

.hero-title {
    font-size: 46px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero-subtitle {
    font-size: 18px;
    color: #dbeafe;
    max-width: 850px;
}

.pill {
    display: inline-block;
    padding: 7px 14px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 700;
    margin-bottom: 15px;
    background-color: rgba(255, 255, 255, 0.17);
    color: white;
}

.metric-card {
    background: white;
    padding: 28px;
    border-radius: 24px;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.08);
    border: 1px solid #e5e7eb;
    margin-bottom: 16px;
}

.metric-label {
    color: #64748b;
    font-size: 15px;
    font-weight: 700;
    margin-bottom: 8px;
}

.metric-value {
    color: #0f172a;
    font-size: 42px;
    font-weight: 850;
}

.section-card {
    background: white;
    padding: 26px;
    border-radius: 24px;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.07);
    border: 1px solid #e5e7eb;
    margin-bottom: 20px;
}

.report-card {
    background: white;
    padding: 22px;
    border-radius: 24px;
    box-shadow: 0 10px 25px rgba(15, 23, 42, 0.07);
    border: 1px solid #e5e7eb;
    margin-bottom: 12px;
}

.resolved-card {
    background: #f8fafc;
    padding: 22px;
    border-radius: 24px;
    box-shadow: 0 8px 20px rgba(15, 23, 42, 0.05);
    border: 1px solid #cbd5e1;
    margin-bottom: 12px;
}

.report-title {
    font-size: 21px;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 7px;
}

.small-text {
    color: #64748b;
    font-size: 14px;
}

.badge {
    display: inline-block;
    padding: 6px 12px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 800;
    margin-right: 8px;
    margin-top: 8px;
}

.status-open {
    background-color: #fef3c7;
    color: #92400e;
}

.status-progress {
    background-color: #dbeafe;
    color: #1d4ed8;
}

.status-resolved {
    background-color: #dcfce7;
    color: #166534;
}

.priority-low {
    background-color: #f1f5f9;
    color: #334155;
}

.priority-medium {
    background-color: #ffedd5;
    color: #c2410c;
}

.priority-high {
    background-color: #fee2e2;
    color: #b91c1c;
}

.footer-box {
    text-align: center;
    color: #64748b;
    margin-top: 35px;
    padding: 20px;
}

.stButton button {
    border-radius: 14px;
    font-weight: 800;
    border: none;
    background: linear-gradient(135deg, #2563eb, #4f46e5);
    color: white;
}

.stButton button:hover {
    background: linear-gradient(135deg, #1d4ed8, #4338ca);
    color: white;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# App data
# -----------------------------
categories = [
    "Broken Desk",
    "Bathroom Issue",
    "Trash / Cleanliness",
    "Missing Supplies",
    "Unsafe Area",
    "Other"
]

locations = [
    "Room 101",
    "Room 202",
    "Science Lab",
    "Library",
    "Cafeteria",
    "Gym",
    "Boys Bathroom",
    "Girls Bathroom",
    "Hallway",
    "Playground"
]

priorities = ["Low", "Medium", "High"]
statuses = ["Open", "In Progress", "Resolved"]
active_statuses = ["Open", "In Progress"]

# Active issues list
if "reports" not in st.session_state:
    st.session_state.reports = [
        {
            "id": 1,
            "title": "Broken chair near window",
            "category": "Broken Desk",
            "location": "Room 202",
            "priority": "Medium",
            "status": "In Progress",
            "description": "One chair is cracked and feels unsafe to sit on.",
            "created": "Today"
        },
        {
            "id": 2,
            "title": "Paper towels missing",
            "category": "Missing Supplies",
            "location": "Girls Bathroom",
            "priority": "Low",
            "status": "Open",
            "description": "No paper towels left after lunch.",
            "created": "Yesterday"
        },
        {
            "id": 3,
            "title": "Wet floor near cafeteria",
            "category": "Unsafe Area",
            "location": "Cafeteria",
            "priority": "High",
            "status": "Open",
            "description": "Water spill near the entrance could cause people to slip.",
            "created": "2 days ago"
        }
    ]

# Resolved issues list
if "resolved_reports" not in st.session_state:
    st.session_state.resolved_reports = []

# This keeps IDs unique even after restoring or resolving issues.
if "next_id" not in st.session_state:
    st.session_state.next_id = 4

# -----------------------------
# Helper functions
# -----------------------------
def add_report(title, category, location, priority, description):
    new_report = {
        "id": st.session_state.next_id,
        "title": title,
        "category": category,
        "location": location,
        "priority": priority,
        "status": "Open",
        "description": description,
        "created": datetime.now().strftime("%b %d, %Y %I:%M %p")
    }

    st.session_state.next_id += 1
    st.session_state.reports.insert(0, new_report)


def update_status(report_id, new_status):
    for report in st.session_state.reports:
        if report["id"] == report_id:
            if new_status == "Resolved":
                report["status"] = "Resolved"
                report["resolved_at"] = datetime.now().strftime("%b %d, %Y %I:%M %p")
                st.session_state.resolved_reports.insert(0, report)
                st.session_state.reports.remove(report)
            else:
                report["status"] = new_status
            break


def restore_issue(report_id):
    for report in st.session_state.resolved_reports:
        if report["id"] == report_id:
            report["status"] = "Open"
            if "resolved_at" in report:
                del report["resolved_at"]
            st.session_state.reports.insert(0, report)
            st.session_state.resolved_reports.remove(report)
            break


def category_icon(category):
    icons = {
        "Broken Desk": "🪑",
        "Bathroom Issue": "🚻",
        "Trash / Cleanliness": "🗑️",
        "Missing Supplies": "📦",
        "Unsafe Area": "⚠️",
        "Other": "📌"
    }
    return icons.get(category, "📌")


def priority_icon(priority):
    if priority == "High":
        return "🔴"
    if priority == "Medium":
        return "🟠"
    return "🟢"


def status_icon(status):
    if status == "Resolved":
        return "✅"
    if status == "In Progress":
        return "🔧"
    return "🕒"


def status_class(status):
    if status == "Resolved":
        return "status-resolved"
    if status == "In Progress":
        return "status-progress"
    return "status-open"


def priority_class(priority):
    if priority == "High":
        return "priority-high"
    if priority == "Medium":
        return "priority-medium"
    return "priority-low"


def show_issue_card(report, card_type="active"):
    safe_title = escape(report["title"])
    safe_category = escape(report["category"])
    safe_location = escape(report["location"])
    safe_created = escape(report["created"])
    safe_description = escape(report["description"])
    safe_resolved_at = escape(report.get("resolved_at", ""))

    card_class = "report-card"
    if card_type == "resolved":
        card_class = "resolved-card"

    resolved_line = ""
    if card_type == "resolved":
        resolved_line = "<p><b>Resolved At:</b> " + safe_resolved_at + "</p>"

    st.markdown(f"""
    <div class="{card_class}">
        <div class="report-title">{category_icon(report['category'])} {safe_title}</div>
        <div class="small-text">📍 {safe_location} &nbsp; | &nbsp; 🗓️ {safe_created}</div>
        <div>
            <span class="badge {priority_class(report['priority'])}">{priority_icon(report['priority'])} {report['priority']} Priority</span>
            <span class="badge {status_class(report['status'])}">{status_icon(report['status'])} {report['status']}</span>
        </div>
        <p><b>Category:</b> {safe_category}</p>
        <p><b>Description:</b> {safe_description}</p>
        {resolved_line}
    </div>
    """, unsafe_allow_html=True)


def get_dashboard_numbers():
    active_issues = len(st.session_state.reports)
    resolved_issues = len(st.session_state.resolved_reports)
    open_issues = 0
    in_progress_issues = 0

    for report in st.session_state.reports:
        if report["status"] == "Open":
            open_issues += 1
        if report["status"] == "In Progress":
            in_progress_issues += 1

    return active_issues, open_issues, in_progress_issues, resolved_issues


def show_header(subtitle):
    st.markdown(f"""
    <div class="hero-box">
        <div class="pill">Student Safety + School Maintenance</div>
        <div class="hero-title">🏫 FixMySchool</div>
        <div class="hero-subtitle">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)

# -----------------------------
# Sidebar page navigation
# -----------------------------
with st.sidebar:
    st.title("🏫 FixMySchool")
    st.write("Choose a page below.")

    page = st.radio(
        "Navigation",
        [
            "🏠 Main Dashboard",
            "📝 Report a Problem",
            "📋 School Issue Board",
            "✅ Resolved Issues"
        ]
    )

    st.markdown("---")
    st.info("Resolved issues are saved separately and can be brought back to the issue board.")

# =====================================================
# PAGE 1: MAIN DASHBOARD
# =====================================================
if page == "🏠 Main Dashboard":
    show_header(
        "Main dashboard showing the number of active issues, open issues, in-progress issues, and resolved issues."
    )

    active_issues, open_issues, in_progress_issues, resolved_issues = get_dashboard_numbers()

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">📋 Active Issues</div>
            <div class="metric-value">{active_issues}</div>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">🕒 Open</div>
            <div class="metric-value">{open_issues}</div>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">🔧 In Progress</div>
            <div class="metric-value">{in_progress_issues}</div>
        </div>
        """, unsafe_allow_html=True)

    with m4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">✅ Resolved</div>
            <div class="metric-value">{resolved_issues}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="section-card">
        <h2>Welcome 👋</h2>
        <p class="small-text">
            Use the sidebar to report a new problem, view active school issues, or check resolved issues.
        </p>
    </div>
    """, unsafe_allow_html=True)

# =====================================================
# PAGE 2: REPORT A PROBLEM
# =====================================================
elif page == "📝 Report a Problem":
    show_header(
        "Report broken desks, bathroom issues, trash, missing supplies, or unsafe areas."
    )

    st.markdown("""
    <div class="section-card">
        <h2>📝 Report a Problem</h2>
        <p class="small-text">Fill out the form below to submit a school issue.</p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("report_form"):
        title = st.text_input("Problem Title")
        category = st.selectbox("Category", categories)
        location = st.selectbox("Location", locations)
        priority = st.radio("Priority", priorities)
        description = st.text_area("Description")

        submitted = st.form_submit_button("Submit Report")

        if submitted:
            if title.strip() == "" or description.strip() == "":
                st.error("Please enter both a title and a description.")
            else:
                add_report(title, category, location, priority, description)
                st.success("Report submitted successfully! It has been added to the School Issue Board.")

    st.markdown("""
    <div class="section-card">
        <h3>Examples</h3>
        <p class="small-text">Broken chair in Room 202, wet floor near cafeteria, bathroom supplies missing, trash near playground.</p>
    </div>
    """, unsafe_allow_html=True)

# =====================================================
# PAGE 3: SCHOOL ISSUE BOARD
# =====================================================
elif page == "📋 School Issue Board":
    show_header(
        "View active issues, filter them, and update their status. Resolved issues move to the Resolved Issues page."
    )

    st.markdown("""
    <div class="section-card">
        <h2>📋 School Issue Board</h2>
        <p class="small-text">Only active issues appear on this page.</p>
    </div>
    """, unsafe_allow_html=True)

    filter_col1, filter_col2, filter_col3, filter_col4 = st.columns(4)

    with filter_col1:
        search_text = st.text_input("Search active reports")
    with filter_col2:
        status_filter = st.selectbox("Status", ["All"] + active_statuses)
    with filter_col3:
        category_filter = st.selectbox("Category", ["All"] + categories)
    with filter_col4:
        priority_filter = st.selectbox("Priority", ["All"] + priorities)

    filtered_reports = []

    for report in st.session_state.reports:
        search_area = (
            report["title"] + " " +
            report["category"] + " " +
            report["location"] + " " +
            report["description"]
        ).lower()

        matches_search = search_text.lower() in search_area
        matches_status = status_filter == "All" or report["status"] == status_filter
        matches_category = category_filter == "All" or report["category"] == category_filter
        matches_priority = priority_filter == "All" or report["priority"] == priority_filter

        if matches_search and matches_status and matches_category and matches_priority:
            filtered_reports.append(report)

    if len(filtered_reports) == 0:
        st.info("No active reports found. Try changing the filters or restore a resolved issue.")

    for report in filtered_reports:
        show_issue_card(report, "active")

        new_status = st.selectbox(
            "Update status for: " + report["title"],
            statuses,
            index=statuses.index(report["status"]),
            key="status_" + str(report["id"])
        )

        if st.button("Save Status", key="save_" + str(report["id"])):
            update_status(report["id"], new_status)
            if new_status == "Resolved":
                st.success("Issue moved to the Resolved Issues page!")
            else:
                st.success("Status updated!")

    st.markdown("---")
    st.subheader("📊 Active Issues Table")

    if len(st.session_state.reports) == 0:
        st.info("There are no active issues right now.")
    else:
        st.table(st.session_state.reports)

# =====================================================
# PAGE 4: RESOLVED ISSUES
# =====================================================
elif page == "✅ Resolved Issues":
    show_header(
        "Review completed issues. If an issue was resolved by mistake, bring it back to the School Issue Board."
    )

    st.markdown("""
    <div class="section-card">
        <h2>✅ Resolved Issues</h2>
        <p class="small-text">Resolved issues are stored here instead of being deleted.</p>
    </div>
    """, unsafe_allow_html=True)

    if len(st.session_state.resolved_reports) == 0:
        st.info("No resolved issues yet.")
    else:
        for report in st.session_state.resolved_reports:
            show_issue_card(report, "resolved")

            if st.button("Bring Back to School Issue Board", key="restore_" + str(report["id"])):
                restore_issue(report["id"])
                st.success("Issue brought back to the School Issue Board!")

        st.markdown("---")
        st.subheader("📊 Resolved Issues Table")
        st.table(st.session_state.resolved_reports)

# -----------------------------
# Footer and run instructions
# -----------------------------
st.markdown("---")
with st.expander("How to run this app"):
    st.code("pip install streamlit", language="bash")
    st.code("streamlit run fixmyschool.py", language="bash")

st.markdown("""
<div class="footer-box">
    Made for a hackathon project • FixMySchool helps students make their school safer and cleaner.
</div>
""", unsafe_allow_html=True)
