import streamlit as st
from datetime import datetime
from html import escape

# =====================================================
# FixMySchool App
# Multi-page Streamlit version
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
    background:
        radial-gradient(circle at top left, rgba(59, 130, 246, 0.18), transparent 32%),
        radial-gradient(circle at top right, rgba(16, 185, 129, 0.15), transparent 28%),
        linear-gradient(135deg, #f8fafc 0%, #eef6ff 45%, #f9fafb 100%);
    color: #0f172a;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
}

section[data-testid="stSidebar"] * {
    color: #f8fafc;
}

section[data-testid="stSidebar"] .stAlert * {
    color: #0f172a;
}

.hero-box {
    background:
        linear-gradient(135deg, rgba(30, 64, 175, 0.96), rgba(79, 70, 229, 0.94)),
        linear-gradient(45deg, #2563eb, #14b8a6);
    padding: 38px;
    border-radius: 30px;
    color: white;
    box-shadow: 0 22px 50px rgba(30, 64, 175, 0.28);
    margin-bottom: 26px;
    border: 1px solid rgba(255, 255, 255, 0.18);
}

.hero-title {
    font-size: 48px;
    font-weight: 900;
    margin-bottom: 8px;
    letter-spacing: -1px;
}

.hero-subtitle {
    font-size: 18px;
    color: #dbeafe;
    max-width: 900px;
    line-height: 1.6;
}

.pill {
    display: inline-block;
    padding: 8px 15px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 800;
    margin-bottom: 16px;
    background-color: rgba(255, 255, 255, 0.18);
    color: white;
    border: 1px solid rgba(255, 255, 255, 0.2);
}

.metric-card {
    background: white;
    padding: 26px;
    border-radius: 26px;
    box-shadow: 0 14px 35px rgba(15, 23, 42, 0.08);
    border: 1px solid #e5e7eb;
    margin-bottom: 16px;
    position: relative;
    overflow: hidden;
}

.metric-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 7px;
    background: linear-gradient(90deg, #2563eb, #14b8a6);
}

.metric-card.open::before {
    background: linear-gradient(90deg, #f59e0b, #f97316);
}

.metric-card.progress::before {
    background: linear-gradient(90deg, #2563eb, #06b6d4);
}

.metric-card.resolved::before {
    background: linear-gradient(90deg, #16a34a, #14b8a6);
}

.metric-label {
    color: #64748b;
    font-size: 15px;
    font-weight: 800;
    margin-bottom: 8px;
}

.metric-value {
    color: #0f172a;
    font-size: 44px;
    font-weight: 900;
    line-height: 1;
}

.metric-note {
    color: #94a3b8;
    font-size: 13px;
    margin-top: 8px;
}

.section-card {
    background: rgba(255, 255, 255, 0.92);
    padding: 26px;
    border-radius: 26px;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.07);
    border: 1px solid #e5e7eb;
    margin-bottom: 20px;
}

.info-strip {
    background: linear-gradient(135deg, #ecfeff, #eff6ff);
    padding: 18px 22px;
    border-radius: 20px;
    border: 1px solid #bae6fd;
    margin-bottom: 20px;
}

.report-card {
    background: white;
    padding: 24px;
    border-radius: 26px;
    box-shadow: 0 10px 26px rgba(15, 23, 42, 0.07);
    border: 1px solid #e5e7eb;
    margin-bottom: 14px;
}

.resolved-card {
    background: linear-gradient(135deg, #f0fdf4, #ffffff);
    padding: 24px;
    border-radius: 26px;
    box-shadow: 0 8px 22px rgba(22, 163, 74, 0.08);
    border: 1px solid #bbf7d0;
    margin-bottom: 14px;
}

.report-title {
    font-size: 22px;
    font-weight: 900;
    color: #0f172a;
    margin-bottom: 8px;
}

.small-text {
    color: #64748b;
    font-size: 14px;
    line-height: 1.6;
}

.badge {
    display: inline-block;
    padding: 7px 13px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 900;
    margin-right: 8px;
    margin-top: 10px;
}

.status-open {
    background-color: #fef3c7;
    color: #92400e;
    border: 1px solid #fde68a;
}

.status-progress {
    background-color: #dbeafe;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
}

.status-resolved {
    background-color: #dcfce7;
    color: #166534;
    border: 1px solid #bbf7d0;
}

.priority-low {
    background-color: #f1f5f9;
    color: #334155;
    border: 1px solid #cbd5e1;
}

.priority-medium {
    background-color: #ffedd5;
    color: #c2410c;
    border: 1px solid #fed7aa;
}

.priority-high {
    background-color: #fee2e2;
    color: #b91c1c;
    border: 1px solid #fecaca;
}

.color-guide {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 14px;
    margin-top: 12px;
}

.guide-item {
    background: white;
    border-radius: 18px;
    padding: 16px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 8px 20px rgba(15, 23, 42, 0.05);
}

.footer-box {
    text-align: center;
    color: #64748b;
    margin-top: 35px;
    padding: 20px;
}

.stButton button {
    border-radius: 14px;
    font-weight: 900;
    border: none;
    background: linear-gradient(135deg, #2563eb, #4f46e5);
    color: white;
    padding: 0.6rem 1.1rem;
}

.stButton button:hover {
    background: linear-gradient(135deg, #1d4ed8, #4338ca);
    color: white;
}

input, textarea, select {
    border-radius: 12px !important;
}

@media screen and (max-width: 900px) {
    .color-guide {
        grid-template-columns: 1fr;
    }

    .hero-title {
        font-size: 36px;
    }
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
sort_options = ["Newest First", "Oldest First", "High Priority First", "Open First", "In Progress First"]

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
            "created": "Today",
            "photo_name": "No photo",
            "photo_bytes": None
        },
        {
            "id": 2,
            "title": "Paper towels missing",
            "category": "Missing Supplies",
            "location": "Girls Bathroom",
            "priority": "Low",
            "status": "Open",
            "description": "No paper towels left after lunch.",
            "created": "Yesterday",
            "photo_name": "No photo",
            "photo_bytes": None
        },
        {
            "id": 3,
            "title": "Wet floor near cafeteria",
            "category": "Unsafe Area",
            "location": "Cafeteria",
            "priority": "High",
            "status": "Open",
            "description": "Water spill near the entrance could cause people to slip.",
            "created": "2 days ago",
            "photo_name": "No photo",
            "photo_bytes": None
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
def add_report(title, category, location, priority, description, uploaded_photo):
    photo_name = "No photo"
    photo_bytes = None

    if uploaded_photo is not None:
        photo_name = uploaded_photo.name
        photo_bytes = uploaded_photo.getvalue()

    new_report = {
        "id": st.session_state.next_id,
        "title": title,
        "category": category,
        "location": location,
        "priority": priority,
        "status": "Open",
        "description": description,
        "created": datetime.now().strftime("%b %d, %Y %I:%M %p"),
        "photo_name": photo_name,
        "photo_bytes": photo_bytes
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


def delete_resolved_issue(report_id):
    st.session_state.resolved_reports = [
        report for report in st.session_state.resolved_reports
        if report["id"] != report_id
    ]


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
    safe_photo_name = escape(report.get("photo_name", "No photo"))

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
        <p><b>Photo:</b> {safe_photo_name}</p>
        {resolved_line}
    </div>
    """, unsafe_allow_html=True)

    if report.get("priority") == "High" and card_type == "active":
        st.warning("Urgent safety alert: This is a High Priority issue and may need immediate attention.")

    if report.get("photo_bytes") is not None:
        st.image(report["photo_bytes"], caption="Uploaded photo: " + report.get("photo_name", "issue photo"))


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


def get_table_rows(reports):
    rows = []

    for report in reports:
        row = {
            "id": report["id"],
            "title": report["title"],
            "category": report["category"],
            "location": report["location"],
            "priority": report["priority"],
            "status": report["status"],
            "description": report["description"],
            "created": report["created"],
            "photo": report.get("photo_name", "No photo")
        }

        if "resolved_at" in report:
            row["resolved_at"] = report["resolved_at"]

        rows.append(row)

    return rows


def sort_reports(reports, sort_option):
    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    status_open_first = {"Open": 1, "In Progress": 2, "Resolved": 3}
    status_progress_first = {"In Progress": 1, "Open": 2, "Resolved": 3}

    if sort_option == "Oldest First":
        return sorted(reports, key=lambda report: report["id"])

    if sort_option == "High Priority First":
        return sorted(reports, key=lambda report: (priority_order.get(report["priority"], 4), -report["id"]))

    if sort_option == "Open First":
        return sorted(reports, key=lambda report: (status_open_first.get(report["status"], 4), -report["id"]))

    if sort_option == "In Progress First":
        return sorted(reports, key=lambda report: (status_progress_first.get(report["status"], 4), -report["id"]))

    return sorted(reports, key=lambda report: report["id"], reverse=True)


def show_header(subtitle):
    st.markdown(f"""
    <div class="hero-box">
        <div class="pill">Student Safety + School Maintenance</div>
        <div class="hero-title">🏫 FixMySchool</div>
        <div class="hero-subtitle">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)


def show_color_guide():
    st.markdown("""
    <div class="section-card">
        <h2>Color Guide</h2>
        <p class="small-text">The app uses colors to help staff understand what needs attention quickly.</p>
        <div class="color-guide">
            <div class="guide-item"><span class="badge status-open">🕒 Open</span><p class="small-text">Needs review.</p></div>
            <div class="guide-item"><span class="badge status-progress">🔧 In Progress</span><p class="small-text">Someone is fixing it.</p></div>
            <div class="guide-item"><span class="badge status-resolved">✅ Resolved</span><p class="small-text">Issue is completed.</p></div>
            <div class="guide-item"><span class="badge priority-high">🔴 High Priority</span><p class="small-text">Safety or urgent issue.</p></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# -----------------------------
# Sidebar page navigation
# -----------------------------
with st.sidebar:
    st.title("🏫 FixMySchool")
    st.write("School issue reporting system")

    page = st.radio(
        "Navigation",
        [
            "🏠 Main Dashboard",
            "📝 Report a Problem",
            "📋 School Issue Board",
            "✅ Resolved Issues"
        ]
    )

# =====================================================
# PAGE 1: MAIN DASHBOARD
# =====================================================
if page == "🏠 Main Dashboard":
    show_header(
        "A clean dashboard for tracking school problems, repairs, and resolved issues."
    )

    active_issues, open_issues, in_progress_issues, resolved_issues = get_dashboard_numbers()

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">📋 Active Issues</div>
            <div class="metric-value">{active_issues}</div>
            <div class="metric-note">Currently on the board</div>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown(f"""
        <div class="metric-card open">
            <div class="metric-label">🕒 Open</div>
            <div class="metric-value">{open_issues}</div>
            <div class="metric-note">Waiting to be handled</div>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown(f"""
        <div class="metric-card progress">
            <div class="metric-label">🔧 In Progress</div>
            <div class="metric-value">{in_progress_issues}</div>
            <div class="metric-note">Being fixed now</div>
        </div>
        """, unsafe_allow_html=True)

    with m4:
        st.markdown(f"""
        <div class="metric-card resolved">
            <div class="metric-label">✅ Resolved</div>
            <div class="metric-value">{resolved_issues}</div>
            <div class="metric-note">Finished issues</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="info-strip">
        <b>How to use:</b> Report problems from the Report page, manage active problems from the Issue Board, and review completed problems from Resolved Issues.
    </div>
    """, unsafe_allow_html=True)

    show_color_guide()

# =====================================================
# PAGE 2: REPORT A PROBLEM
# =====================================================
elif page == "📝 Report a Problem":
    show_header(
        "Submit a new school issue so staff can see it, prioritize it, and fix it."
    )

    st.markdown("""
    <div class="section-card">
        <h2>📝 Report a Problem</h2>
        <p class="small-text">Use clear details so staff can find and fix the issue faster.</p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("report_form"):
        title = st.text_input("Problem Title")
        category = st.selectbox("Category", categories)
        location = st.selectbox("Location", locations)
        priority = st.radio("Priority", priorities)

        if priority == "High":
            st.warning("High priority should be used for urgent safety problems, like wet floors, broken glass, or unsafe areas.")

        description = st.text_area("Description")
        uploaded_photo = st.file_uploader("Optional: Upload a photo of the issue", type=["png", "jpg", "jpeg"])

        submitted = st.form_submit_button("Submit Report")

        if submitted:
            if title.strip() == "" or description.strip() == "":
                st.error("Please enter both a title and a description.")
            else:
                add_report(title, category, location, priority, description, uploaded_photo)
                st.success("Report submitted successfully! It has been added to the School Issue Board.")

    st.markdown("""
    <div class="info-strip">
        <b>Good report example:</b> Wet floor near the cafeteria entrance after lunch. People might slip, so it should be cleaned quickly.
    </div>
    """, unsafe_allow_html=True)

# =====================================================
# PAGE 3: SCHOOL ISSUE BOARD
# =====================================================
elif page == "📋 School Issue Board":
    show_header(
        "View active issues, filter them, sort them, update their status, and move completed items to Resolved Issues."
    )

    st.markdown("""
    <div class="section-card">
        <h2>📋 School Issue Board</h2>
        <p class="small-text">Active issues appear here. Resolved issues move to their own page.</p>
    </div>
    """, unsafe_allow_html=True)

    filter_col1, filter_col2, filter_col3, filter_col4, filter_col5 = st.columns(5)

    with filter_col1:
        search_text = st.text_input("Search active reports")
    with filter_col2:
        status_filter = st.selectbox("Status", ["All"] + active_statuses)
    with filter_col3:
        category_filter = st.selectbox("Category", ["All"] + categories)
    with filter_col4:
        priority_filter = st.selectbox("Priority", ["All"] + priorities)
    with filter_col5:
        sort_option = st.selectbox("Sort by", sort_options)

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

    filtered_reports = sort_reports(filtered_reports, sort_option)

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
        st.table(get_table_rows(sort_reports(st.session_state.reports, sort_option)))

# =====================================================
# PAGE 4: RESOLVED ISSUES
# =====================================================
elif page == "✅ Resolved Issues":
    show_header(
        "Completed issues are stored here, and they can be restored or deleted if needed."
    )

    st.markdown("""
    <div class="section-card">
        <h2>✅ Resolved Issues</h2>
        <p class="small-text">Resolved issues are saved instead of deleted.</p>
    </div>
    """, unsafe_allow_html=True)

    if len(st.session_state.resolved_reports) == 0:
        st.info("No resolved issues yet.")
    else:
        for report in st.session_state.resolved_reports:
            show_issue_card(report, "resolved")

            restore_col, delete_col = st.columns(2)

            with restore_col:
                if st.button("Bring Back to School Issue Board", key="restore_" + str(report["id"])):
                    restore_issue(report["id"])
                    st.success("Issue brought back to the School Issue Board!")

            with delete_col:
                if st.button("Delete Resolved Issue", key="delete_" + str(report["id"])):
                    delete_resolved_issue(report["id"])
                    st.success("Resolved issue deleted!")

        st.markdown("---")
        st.subheader("📊 Resolved Issues Table")
        st.table(get_table_rows(st.session_state.resolved_reports))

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
