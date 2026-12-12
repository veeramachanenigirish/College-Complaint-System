import html
import pandas as pd
import plotly.express as px
import streamlit as st

import database


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Amrita Vishwa Vidyapeetham | Campus Care Portal",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================
# CONSTANTS & COLOR SYSTEM
# ==========================================

PAGES = [
    "Dashboard",
    "Submit Complaint",
    "Track Complaint",
    "Admin Dashboard",
]

PAGE_LABELS = {
    "Dashboard": "🏠  Dashboard",
    "Submit Complaint": "📝  Submit Complaint",
    "Track Complaint": "🔍  Track Complaint",
    "Admin Dashboard": "🔐  Admin Dashboard",
}

CATEGORIES = [
    "Classroom",
    "Computer Lab",
    "Library",
    "Hostel",
    "Transport",
    "Drinking Water",
    "Other",
]

DEPARTMENTS = [
    "CSE",
    "AIML",
    "ECE",
    "EEE",
    "IT",
    "MECH",
    "CIVIL",
    "Other",
]

STATUS_OPTIONS = [
    "Pending",
    "In Progress",
    "Resolved",
]

CATEGORY_COLORS = {
    "Classroom": "#2563EB",       # Blue
    "Computer Lab": "#7C3AED",    # Purple
    "Library": "#16A34A",         # Green
    "Hostel": "#DC2626",          # Red
    "Transport": "#EA580C",       # Orange
    "Drinking Water": "#0891B2",  # Cyan
    "Other": "#6B7280",           # Grey
}

CATEGORY_BG_COLORS = {
    "Classroom": "#EFF6FF",
    "Computer Lab": "#F5F3FF",
    "Library": "#F0FDF4",
    "Hostel": "#FEF2F2",
    "Transport": "#FFF7ED",
    "Drinking Water": "#ECFEFF",
    "Other": "#F3F4F6",
}

CATEGORY_ICONS = {
    "Classroom": "🏫",
    "Computer Lab": "💻",
    "Library": "📚",
    "Hostel": "🏠",
    "Transport": "🚌",
    "Drinking Water": "💧",
    "Other": "📌",
}

STATUS_COLORS = {
    "Pending": "#DC2626",      # Red
    "In Progress": "#EA580C",  # Orange
    "Resolved": "#16A34A",     # Green
}

STATUS_BG_COLORS = {
    "Pending": "#FEF2F2",
    "In Progress": "#FFF7ED",
    "Resolved": "#F0FDF4",
}

STATUS_ICONS = {
    "Pending": "🔴",
    "In Progress": "🟠",
    "Resolved": "🟢",
}


# ==========================================
# STYLING (RED, BLACK & WHITE THEME)
# ==========================================

def inject_custom_css():
    """Inject modern Red, Black, and White theme CSS into the Streamlit app."""
    st.markdown(
        """
<style>
:root {
    --amrita-red: #C8102E;
    --amrita-red-dark: #9B0B23;
    --amrita-black: #0D0D10;
    --amrita-charcoal: #1A1A20;
    --amrita-white: #FFFFFF;
    --amrita-bg: #F6F7F9;
    --amrita-border: #E5E7EB;
    --amrita-muted: #6B7280;
}

.stApp {
    background-color: var(--amrita-bg);
    color: var(--amrita-black);
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
    max-width: 1280px;
}

/* Sidebar: Sleek Black with Red & White Accents */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #09090B 0%, #141418 100%);
    border-right: 3px solid var(--amrita-red);
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] div {
    color: #F9FAFB;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > div {
    gap: 0.45rem;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label,
[data-testid="stSidebar"] [data-testid="stRadio"] label p,
[data-testid="stSidebar"] [data-testid="stRadio"] label span {
    color: #F9FAFB !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background-color: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 10px;
    padding: 0.6rem 0.9rem;
    transition: all 0.2s ease;
    cursor: pointer;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background-color: rgba(200, 16, 46, 0.22);
    border-color: rgba(200, 16, 46, 0.65);
}

/* Headings & Main Content Readability (even if browser prefers dark mode) */
[data-testid="stAppViewContainer"] h1,
[data-testid="stAppViewContainer"] h2,
[data-testid="stAppViewContainer"] h3,
[data-testid="stAppViewContainer"] h4 {
    color: var(--amrita-black) !important;
    letter-spacing: -0.015em;
}

[data-testid="stMainBlockContainer"] [data-testid="stWidgetLabel"],
[data-testid="stMainBlockContainer"] [data-testid="stWidgetLabel"] p,
[data-testid="stMainBlockContainer"] [data-testid="stWidgetLabel"] label,
[data-testid="stMainBlockContainer"] [data-testid="stMarkdownContainer"] p,
[data-testid="stMainBlockContainer"] [data-testid="stCaptionContainer"] p {
    color: #111827 !important;
}

/* Preserve white text inside dark hero banners and dark confirmation cards */
.portal-hero,
[data-testid="stMainBlockContainer"] .portal-hero .portal-hero-title,
[data-testid="stMainBlockContainer"] .portal-hero .portal-hero-badge,
.success-id-box {
    color: #FFFFFF !important;
}

[data-testid="stMainBlockContainer"] .portal-hero p,
[data-testid="stMainBlockContainer"] .portal-hero .portal-hero-sub {
    color: #E5E7EB !important;
}

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #D1D5DB !important;
    border-radius: 10px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #9CA3AF !important;
}

[data-testid="stMainBlockContainer"] [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #D1D5DB !important;
    border-radius: 10px !important;
}

[data-testid="stMainBlockContainer"] [data-baseweb="select"] span,
[data-testid="stMainBlockContainer"] [data-baseweb="select"] div {
    color: #111827 !important;
}

/* Disable chart edit toolbars / modebars completely */
.js-plotly-plot .plotly .modebar,
[data-testid="stPlotlyChart"] [data-testid="stElementToolbar"],
[data-testid="stPlotlyChart"] button[title] {
    display: none !important;
}

/* Styled native bordered containers for chart cards */
[data-testid="stMainBlockContainer"] [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #E5E7EB !important;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
    padding: 0.35rem 0.5rem;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button,
button[kind="primary"],
button[data-testid="stBaseButton-primary"] {
    background-color: var(--amrita-red) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px;
    padding: 0.6rem 1.25rem;
    font-weight: 600;
    box-shadow: 0 3px 10px rgba(200, 16, 46, 0.22);
    transition: all 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button:hover,
button[kind="primary"]:hover,
button[data-testid="stBaseButton-primary"]:hover {
    background-color: var(--amrita-red-dark) !important;
    color: #FFFFFF !important;
    transform: translateY(-1px);
    box-shadow: 0 5px 14px rgba(200, 16, 46, 0.32);
}

.stButton > button:active,
.stFormSubmitButton > button:active {
    transform: translateY(0px);
}

/* Secondary / Dark style buttons */
button[kind="secondary"],
button[data-testid="stBaseButton-secondary"] {
    background-color: var(--amrita-black) !important;
    color: #FFFFFF !important;
    border: 1px solid #27272A !important;
    box-shadow: 0 3px 10px rgba(0, 0, 0, 0.16) !important;
}

button[kind="secondary"]:hover,
button[data-testid="stBaseButton-secondary"]:hover {
    background-color: #27272A !important;
    color: #FFFFFF !important;
}

/* Ensure inner markdown <p> / <span> inside ALL buttons is always crisp white */
[data-testid="stMainBlockContainer"] .stButton button,
[data-testid="stMainBlockContainer"] .stButton button *,
[data-testid="stMainBlockContainer"] .stFormSubmitButton button,
[data-testid="stMainBlockContainer"] .stFormSubmitButton button *,
[data-testid="stMainBlockContainer"] .stDownloadButton button,
[data-testid="stMainBlockContainer"] .stDownloadButton button * {
    color: #FFFFFF !important;
}

/* Inputs & Form Container */
[data-testid="stForm"] {
    background-color: #FFFFFF;
    padding: 1.5rem;
    border-radius: 16px;
    border: 1px solid var(--amrita-border);
    box-shadow: 0 4px 18px rgba(0, 0, 0, 0.05);
}

/* Portal Hero Header */
.portal-hero {
    background: linear-gradient(120deg, #0D0D10 0%, #1C1C22 65%, #9B0B23 100%);
    color: #FFFFFF;
    padding: 1.65rem 2rem;
    border-radius: 16px;
    border-left: 6px solid #C8102E;
    box-shadow: 0 8px 24px rgba(13, 13, 16, 0.14);
    margin-bottom: 1.25rem;
}

.portal-hero-badge {
    display: inline-block;
    background-color: #C8102E;
    color: #FFFFFF;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    padding: 0.25rem 0.7rem;
    border-radius: 999px;
    text-transform: uppercase;
    margin-bottom: 0.55rem;
}

.portal-hero-title {
    font-size: 1.75rem;
    font-weight: 800;
    color: #FFFFFF !important;
    margin: 0 0 0.3rem 0;
    line-height: 1.2;
}

.portal-hero-sub {
    color: #E5E7EB;
    font-size: 0.96rem;
    margin: 0;
}

/* Modern KPI Stat Cards */
.kpi-card {
    background-color: #FFFFFF;
    border-radius: 14px;
    padding: 1.15rem 1.25rem;
    border: 1px solid #E5E7EB;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    height: 100%;
}

.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.09);
}

.kpi-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.55rem;
}

.kpi-label {
    font-size: 0.85rem;
    font-weight: 700;
    color: #4B5563;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}

.kpi-icon {
    width: 34px;
    height: 34px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.05rem;
}

.kpi-value {
    font-size: 2.05rem;
    font-weight: 800;
    color: #0D0D10;
    line-height: 1.1;
    margin-bottom: 0.35rem;
}

.kpi-sub {
    font-size: 0.8rem;
    color: #6B7280;
    font-weight: 500;
}

/* Content Card */
.surface-card {
    background-color: #FFFFFF;
    border-radius: 14px;
    padding: 1.25rem 1.4rem;
    border: 1px solid #E5E7EB;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
    margin-bottom: 1rem;
}

/* Complaint Card */
.complaint-card {
    background-color: #FFFFFF;
    border-radius: 14px;
    padding: 1.15rem 1.35rem;
    border: 1px solid #E5E7EB;
    box-shadow: 0 3px 14px rgba(0, 0, 0, 0.05);
    margin-bottom: 0.9rem;
    transition: box-shadow 0.2s ease;
}

.complaint-card:hover {
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.09);
}

.complaint-card-top {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.6rem;
}

.complaint-badges {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.45rem;
}

.id-pill {
    background-color: #0D0D10;
    color: #FFFFFF;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 0.24rem 0.62rem;
    border-radius: 8px;
}

.badge-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 0.24rem 0.68rem;
    border-radius: 999px;
}

.complaint-title {
    font-size: 1.08rem;
    font-weight: 700;
    color: #0D0D10;
    margin: 0.2rem 0 0.45rem 0;
}

.complaint-desc {
    font-size: 0.92rem;
    color: #374151;
    line-height: 1.5;
    margin: 0 0 0.75rem 0;
}

.complaint-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 1rem;
    font-size: 0.82rem;
    color: #6B7280;
    border-top: 1px solid #F3F4F6;
    padding-top: 0.6rem;
}

/* Status Stepper for Track Page */
.stepper-wrap {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 0.75rem;
    margin: 1rem 0 1.25rem 0;
}

.step-box {
    background-color: #F9FAFB;
    border: 1px solid #E5E7EB;
    border-radius: 12px;
    padding: 0.75rem 0.9rem;
    text-align: center;
}

.step-title {
    font-size: 0.85rem;
    font-weight: 700;
    margin-bottom: 0.15rem;
}

.step-sub {
    font-size: 0.75rem;
    color: #6B7280;
}

/* Category Legend Strip */
.legend-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin: 0.5rem 0 1rem 0;
}

/* Confirmation Box */
.success-id-box {
    background: linear-gradient(135deg, #0D0D10 0%, #1F1F26 100%);
    color: #FFFFFF;
    border-radius: 14px;
    border-left: 6px solid #16A34A;
    padding: 1.25rem 1.5rem;
    margin: 1rem 0;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.12);
}

/* Responsive Tweaks */
@media (max-width: 768px) {
    .portal-hero {
        padding: 1.2rem 1.2rem;
    }
    .portal-hero-title {
        font-size: 1.35rem;
    }
    .stepper-wrap {
        grid-template-columns: 1fr;
    }
    .kpi-value {
        font-size: 1.65rem;
    }
}
</style>
""",
        unsafe_allow_html=True,
    )


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def navigate_to(page_name):
    """Callback to switch active navigation page cleanly."""
    st.session_state["nav_page"] = page_name


def go_track_complaint(complaint_id):
    """Callback to navigate to Track Complaint with a prefilled complaint ID."""
    st.session_state["prefill_track_id"] = str(complaint_id)
    st.session_state["nav_page"] = "Track Complaint"


def complaints_to_dataframe(complaints):
    """Convert raw SQLite complaint tuples into a clean pandas DataFrame."""
    columns = [
        "ID",
        "Student Name",
        "Roll Number",
        "Department",
        "Category",
        "Title",
        "Description",
        "Status",
    ]
    if not complaints:
        return pd.DataFrame(columns=columns)
    return pd.DataFrame(complaints, columns=columns)


def filter_complaints(df, search_query="", category="All", department="All", status="All"):
    """Filter complaints DataFrame by text query, category, department, and status."""
    if df.empty:
        return df

    filtered = df.copy()

    if category != "All":
        filtered = filtered[filtered["Category"] == category]

    if department != "All":
        filtered = filtered[filtered["Department"] == department]

    if status != "All":
        filtered = filtered[filtered["Status"] == status]

    query = search_query.strip().lower()
    if query:
        clean_id_query = query.lstrip("#")
        mask = (
            filtered["ID"].astype(str).str.lower().str.contains(clean_id_query, regex=False)
            | filtered["Student Name"].astype(str).str.lower().str.contains(query, regex=False)
            | filtered["Roll Number"].astype(str).str.lower().str.contains(query, regex=False)
            | filtered["Department"].astype(str).str.lower().str.contains(query, regex=False)
            | filtered["Category"].astype(str).str.lower().str.contains(query, regex=False)
            | filtered["Title"].astype(str).str.lower().str.contains(query, regex=False)
            | filtered["Description"].astype(str).str.lower().str.contains(query, regex=False)
        )
        filtered = filtered[mask]

    return filtered


def badge_html(label, text_color, bg_color, border_color, icon=""):
    """Build an HTML badge pill with escaped text."""
    safe_label = html.escape(str(label))
    prefix = f"{icon} " if icon else ""
    return (
        f'<span class="badge-pill" style="color:{text_color};'
        f'background-color:{bg_color};border:1px solid {border_color};">'
        f"{prefix}{safe_label}</span>"
    )


def render_hero_banner(title, subtitle, badge_text="AMRITA VISHWA VIDYAPEETHAM"):
    """Render the top Red-Black-White portal hero banner."""
    safe_title = html.escape(title)
    safe_sub = html.escape(subtitle)
    safe_badge = html.escape(badge_text)
    st.markdown(
        f"""
<div class="portal-hero">
<div class="portal-hero-badge">{safe_badge}</div>
<div class="portal-hero-title">{safe_title}</div>
<p class="portal-hero-sub">{safe_sub}</p>
</div>
""",
        unsafe_allow_html=True,
    )


def render_stat_card(title, value, subtitle, accent_color, icon_bg, icon):
    """Render a modern white KPI card with colored accent border and shadow."""
    safe_title = html.escape(str(title))
    safe_sub = html.escape(str(subtitle))
    st.markdown(
        f"""
<div class="kpi-card" style="border-top: 4px solid {accent_color};">
<div class="kpi-header">
<span class="kpi-label">{safe_title}</span>
<span class="kpi-icon" style="background-color:{icon_bg};color:{accent_color};">{icon}</span>
</div>
<div class="kpi-value">{value}</div>
<div class="kpi-sub">{safe_sub}</div>
</div>
""",
        unsafe_allow_html=True,
    )


def render_complaint_card(row, compact=False):
    """Render a complaint record as a styled card using category and status colors."""
    cid = int(row["ID"])
    name = html.escape(str(row["Student Name"]))
    roll = html.escape(str(row["Roll Number"]))
    dept = html.escape(str(row["Department"]))
    category = str(row["Category"])
    title = html.escape(str(row["Title"]))
    raw_desc = str(row["Description"])
    if compact and len(raw_desc) > 160:
        raw_desc = raw_desc[:157].rstrip() + "..."
    desc = html.escape(raw_desc)
    status = str(row["Status"])

    cat_color = CATEGORY_COLORS.get(category, "#6B7280")
    cat_bg = CATEGORY_BG_COLORS.get(category, "#F3F4F6")
    cat_icon = CATEGORY_ICONS.get(category, "📌")

    stat_color = STATUS_COLORS.get(status, "#6B7280")
    stat_bg = STATUS_BG_COLORS.get(status, "#F3F4F6")
    stat_icon = STATUS_ICONS.get(status, "•")

    cat_badge = badge_html(category, cat_color, cat_bg, f"{cat_color}55", cat_icon)
    stat_badge = badge_html(status, stat_color, stat_bg, f"{stat_color}66", stat_icon)

    st.markdown(
        f"""
<div class="complaint-card" style="border-left: 5px solid {cat_color};">
<div class="complaint-card-top">
<div class="complaint-badges">
<span class="id-pill">ID #{cid}</span>
{cat_badge}
</div>
<div>{stat_badge}</div>
</div>
<div class="complaint-title">{title}</div>
<p class="complaint-desc">{desc}</p>
<div class="complaint-meta">
<span>👤 <strong>{name}</strong></span>
<span>🪪 Roll: <strong>{roll}</strong></span>
<span>🏛️ Dept: <strong>{dept}</strong></span>
</div>
</div>
""",
        unsafe_allow_html=True,
    )


def render_category_legend():
    """Render consistent color pills for all complaint categories."""
    pills = "".join(
        badge_html(
            cat,
            CATEGORY_COLORS[cat],
            CATEGORY_BG_COLORS[cat],
            f"{CATEGORY_COLORS[cat]}55",
            CATEGORY_ICONS[cat],
        )
        for cat in CATEGORIES
    )
    st.markdown(f'<div class="legend-strip">{pills}</div>', unsafe_allow_html=True)


def render_status_stepper(status):
    """Render a 3-stage visual status stepper for complaint tracking."""
    stages = [
        ("Pending", "Complaint Logged", "#DC2626", "#FEF2F2"),
        ("In Progress", "Under Review & Action", "#EA580C", "#FFF7ED"),
        ("Resolved", "Issue Addressed", "#16A34A", "#F0FDF4"),
    ]
    current_idx = STATUS_OPTIONS.index(status) if status in STATUS_OPTIONS else 0

    boxes = []
    for idx, (stage_name, stage_sub, color, bg) in enumerate(stages):
        is_active = idx == current_idx
        is_completed = idx < current_idx
        if is_active:
            style = f"background-color:{bg};border:2px solid {color};"
            title_color = color
            prefix = STATUS_ICONS.get(stage_name, "●")
        elif is_completed:
            style = "background-color:#F0FDF4;border:1px solid #86EFAC;"
            title_color = "#15803D"
            prefix = "✓"
        else:
            style = "background-color:#F9FAFB;border:1px solid #E5E7EB;opacity:0.72;"
            title_color = "#6B7280"
            prefix = "○"

        boxes.append(
            f'<div class="step-box" style="{style}">'
            f'<div class="step-title" style="color:{title_color};">{prefix} {stage_name}</div>'
            f'<div class="step-sub">{stage_sub}</div>'
            f"</div>"
        )

    st.markdown(f'<div class="stepper-wrap">{"".join(boxes)}</div>', unsafe_allow_html=True)


def render_sidebar():
    """Render the Black/Red/White navigation sidebar and live portal summary."""
    st.sidebar.markdown(
        """
<div style="padding: 0.4rem 0 0.6rem 0;">
<div style="font-size:0.72rem;font-weight:700;letter-spacing:0.12em;color:#EF4444 !important;text-transform:uppercase;">
Amrita Vishwa Vidyapeetham
</div>
<div style="font-size:1.35rem;font-weight:800;color:#FFFFFF !important;margin-top:0.2rem;">
🎓 Campus Care
</div>
<div style="font-size:0.82rem;color:#9CA3AF !important;margin-top:0.15rem;">
College Complaint Management Portal
</div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.sidebar.divider()

    selected_page = st.sidebar.radio(
        "Navigation",
        PAGES,
        key="nav_page",
        format_func=lambda p: PAGE_LABELS[p],
    )

    st.sidebar.divider()

    total, pending, progress, resolved = database.get_complaint_statistics()
    st.sidebar.markdown(
        f"""
<div style="background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.1);border-radius:12px;padding:0.85rem 1rem;">
<div style="font-size:0.74rem;font-weight:700;color:#EF4444 !important;text-transform:uppercase;letter-spacing:0.06em;margin-bottom:0.45rem;">
Live Database Summary
</div>
<div style="display:flex;justify-content:space-between;font-size:0.86rem;margin-bottom:0.25rem;">
<span>Total</span><strong>{total}</strong>
</div>
<div style="display:flex;justify-content:space-between;font-size:0.86rem;margin-bottom:0.25rem;">
<span>🔴 Pending</span><strong>{pending}</strong>
</div>
<div style="display:flex;justify-content:space-between;font-size:0.86rem;margin-bottom:0.25rem;">
<span>🟠 In Progress</span><strong>{progress}</strong>
</div>
<div style="display:flex;justify-content:space-between;font-size:0.86rem;">
<span>🟢 Resolved</span><strong>{resolved}</strong>
</div>
</div>
""",
        unsafe_allow_html=True,
    )

    if st.session_state.get("admin_logged_in", False):
        st.sidebar.markdown(
            """
<div style="margin-top:0.75rem;padding:0.55rem 0.8rem;border-radius:10px;background:rgba(22,163,74,0.18);border:1px solid rgba(22,163,74,0.45);font-size:0.82rem;">
🔓 Admin Session Active
</div>
""",
            unsafe_allow_html=True,
        )

    return selected_page


# ==========================================
# PAGE 1: DASHBOARD
# ==========================================

def render_dashboard_page():
    """Render the main Dashboard with live KPIs, charts, and recent activity."""
    render_hero_banner(
        "Campus Care Complaint Dashboard",
        "Amrita Vishwa Vidyapeetham centralized student grievance & campus issue tracking portal.",
    )

    action_col1, action_col2, action_col3 = st.columns([1.4, 1.4, 3.2])
    with action_col1:
        st.button(
            "📝 Submit Complaint",
            key="dash_quick_submit",
            type="primary",
            width="stretch",
            on_click=navigate_to,
            args=("Submit Complaint",),
        )
    with action_col2:
        st.button(
            "🔍 Track My Complaint",
            key="dash_quick_track",
            type="secondary",
            width="stretch",
            on_click=navigate_to,
            args=("Track Complaint",),
        )

    st.write("")

    total, pending, progress, resolved = database.get_complaint_statistics()

    def pct_text(count):
        if total == 0:
            return "No records yet"
        return f"{(count / total) * 100:.1f}% of total complaints"

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    with kpi1:
        render_stat_card(
            "Total Complaints",
            total,
            "All recorded submissions",
            "#0D0D10",
            "#F3F4F6",
            "📊",
        )
    with kpi2:
        render_stat_card(
            "Pending",
            pending,
            pct_text(pending),
            STATUS_COLORS["Pending"],
            STATUS_BG_COLORS["Pending"],
            "🔴",
        )
    with kpi3:
        render_stat_card(
            "In Progress",
            progress,
            pct_text(progress),
            STATUS_COLORS["In Progress"],
            STATUS_BG_COLORS["In Progress"],
            "🟠",
        )
    with kpi4:
        render_stat_card(
            "Resolved",
            resolved,
            pct_text(resolved),
            STATUS_COLORS["Resolved"],
            STATUS_BG_COLORS["Resolved"],
            "🟢",
        )

    st.write("")
    st.subheader("📈 Live Complaint Analytics")

    complaints = database.get_all_complaints()
    df = complaints_to_dataframe(complaints)

    if not df.empty:
        chart_col1, chart_col2 = st.columns(2)
        chart_config = {
            "displayModeBar": False,
            "displaylogo": False,
            "editable": False,
            "scrollZoom": False,
        }

        with chart_col1:
            with st.container(border=True):
                st.markdown("#### Complaints by Status")

                status_counts = (
                    df["Status"]
                    .value_counts()
                    .reindex(STATUS_OPTIONS, fill_value=0)
                    .reset_index()
                )
                status_counts.columns = ["Status", "Count"]
                status_counts_nonzero = status_counts[status_counts["Count"] > 0]

                fig_status = px.pie(
                    status_counts_nonzero,
                    values="Count",
                    names="Status",
                    hole=0.5,
                    color="Status",
                    color_discrete_map=STATUS_COLORS,
                )
                fig_status.update_traces(
                    textposition="inside",
                    textinfo="percent+value",
                    textfont=dict(color="white", size=13),
                    hovertemplate="<b>%{label}</b><br>Count: %{value}<br>Share: %{percent}<extra></extra>",
                )
                fig_status.update_layout(
                    margin=dict(t=20, b=20, l=10, r=10),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(color="#0D0D10"),
                    dragmode=False,
                    clickmode="none",
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=-0.12,
                        xanchor="center",
                        x=0.5,
                        itemclick=False,
                        itemdoubleclick=False,
                        font=dict(color="#0D0D10"),
                    ),
                    annotations=[
                        dict(
                            text=f"<b>{total}</b><br>Total",
                            x=0.5,
                            y=0.5,
                            font_size=16,
                            showarrow=False,
                            font=dict(color="#0D0D10"),
                        )
                    ],
                )
                st.plotly_chart(fig_status, width="stretch", config=chart_config, theme=None)

        with chart_col2:
            with st.container(border=True):
                st.markdown("#### Complaints by Category")

                category_counts = (
                    df["Category"]
                    .value_counts()
                    .reindex(CATEGORIES, fill_value=0)
                    .reset_index()
                )
                category_counts.columns = ["Category", "Count"]

                fig_cat = px.bar(
                    category_counts,
                    x="Category",
                    y="Count",
                    color="Category",
                    text="Count",
                    color_discrete_map=CATEGORY_COLORS,
                )
                fig_cat.update_traces(
                    textposition="outside",
                    textfont=dict(color="#0D0D10"),
                    hovertemplate="<b>%{x}</b><br>Complaints: %{y}<extra></extra>",
                )
                fig_cat.update_layout(
                    showlegend=False,
                    margin=dict(t=25, b=20, l=10, r=10),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(color="#0D0D10"),
                    dragmode=False,
                    clickmode="none",
                    xaxis_title="",
                    yaxis_title="Number of Complaints",
                    yaxis=dict(
                        dtick=1,
                        gridcolor="#F3F4F6",
                        rangemode="tozero",
                        fixedrange=True,
                        tickfont=dict(color="#0D0D10"),
                        title_font=dict(color="#0D0D10"),
                    ),
                    xaxis=dict(
                        tickangle=-20,
                        fixedrange=True,
                        tickfont=dict(color="#0D0D10"),
                    ),
                )
                st.plotly_chart(fig_cat, width="stretch", config=chart_config, theme=None)

        st.markdown("**Category Color Guide**")
        render_category_legend()

        st.divider()

        header_col, export_col = st.columns([3.5, 1.5])
        with header_col:
            st.subheader("🕒 Recent Complaints & Activity")
        with export_col:
            csv_data = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="⬇️ Download CSV",
                data=csv_data,
                file_name="amrita_complaints_report.csv",
                mime="text/csv",
                width="stretch",
                key="dash_download_csv",
            )

        f1, f2, f3 = st.columns([2.2, 1.2, 1.2])
        with f1:
            dash_search = st.text_input(
                "Search recent complaints",
                placeholder="Search by ID, title, student, roll number, or keyword...",
                key="dash_search",
            )
        with f2:
            dash_cat = st.selectbox(
                "Filter Category",
                ["All"] + CATEGORIES,
                key="dash_cat_filter",
            )
        with f3:
            dash_status = st.selectbox(
                "Filter Status",
                ["All"] + STATUS_OPTIONS,
                key="dash_status_filter",
            )

        filtered_df = filter_complaints(
            df,
            search_query=dash_search,
            category=dash_cat,
            status=dash_status,
        )

        if filtered_df.empty:
            st.info("No complaints match your current search or filter criteria.")
        else:
            recent_df = filtered_df.head(6)
            st.caption(f"Showing {len(recent_df)} of {len(filtered_df)} matching complaints (newest first).")
            for _, row in recent_df.iterrows():
                render_complaint_card(row, compact=True)
    else:
        st.info("No complaints have been submitted yet. Submit the first complaint to populate analytics.")


# ==========================================
# PAGE 2: SUBMIT COMPLAINT
# ==========================================

def render_submit_page():
    """Render the complaint submission form with full validation and ID generation."""
    render_hero_banner(
        "Submit a Complaint",
        "Report campus, hostel, classroom, lab, or facility issues. Every submission receives a unique tracking ID.",
    )

    if "submit_form_version" not in st.session_state:
        st.session_state["submit_form_version"] = 0

    last_submitted = st.session_state.get("last_submitted_complaint")
    if last_submitted:
        cid = last_submitted["id"]
        cat = last_submitted["category"]
        title = html.escape(last_submitted["title"])
        cat_color = CATEGORY_COLORS.get(cat, "#6B7280")
        cat_bg = CATEGORY_BG_COLORS.get(cat, "#F3F4F6")
        cat_icon = CATEGORY_ICONS.get(cat, "📌")
        cat_badge = badge_html(cat, cat_color, cat_bg, f"{cat_color}66", cat_icon)

        st.success(f"Complaint submitted successfully! Your unique Complaint ID is #{cid}.")
        st.markdown(
            f"""
<div class="success-id-box">
<div style="font-size:0.78rem;text-transform:uppercase;letter-spacing:0.08em;color:#86EFAC;font-weight:700;">
Submission Confirmed
</div>
<div style="font-size:1.55rem;font-weight:800;margin:0.25rem 0;">
Complaint ID: #{cid}
</div>
<div style="font-size:0.95rem;color:#E5E7EB;margin-bottom:0.65rem;">
<strong>{title}</strong>
</div>
<div style="display:flex;flex-wrap:wrap;gap:0.5rem;align-items:center;">
{cat_badge}
<span class="badge-pill" style="color:#DC2626;background-color:#FEF2F2;border:1px solid #FCA5A5;">🔴 Status: Pending</span>
</div>
</div>
""",
            unsafe_allow_html=True,
        )

        st.button(
            f"🔍 Track Complaint #{cid} Now",
            key="go_track_new",
            on_click=go_track_complaint,
            args=(cid,),
        )

    st.markdown("**Select the appropriate category below (color-coded across the portal):**")
    render_category_legend()

    ver = st.session_state["submit_form_version"]

    with st.form(f"complaint_form_{ver}"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input(
                "Student Name *",
                placeholder="Enter your full name",
                key=f"sub_name_{ver}",
            )
            department = st.selectbox(
                "Department *",
                DEPARTMENTS,
                key=f"sub_dept_{ver}",
            )
        with col2:
            roll = st.text_input(
                "Roll Number *",
                placeholder="e.g., AV.SC.U4CSE23001",
                key=f"sub_roll_{ver}",
            )
            category = st.selectbox(
                "Complaint Category *",
                CATEGORIES,
                key=f"sub_cat_{ver}",
            )

        title = st.text_input(
            "Complaint Title *",
            placeholder="Brief, clear summary of the issue",
            key=f"sub_title_{ver}",
        )

        description = st.text_area(
            "Complaint Description *",
            placeholder="Describe the issue in detail (include room/block/bus number, time, and impact)...",
            height=140,
            key=f"sub_desc_{ver}",
        )

        submitted = st.form_submit_button("🚀 Submit Complaint", width="stretch")

        if submitted:
            clean_name = name.strip()
            clean_roll = roll.strip()
            clean_title = title.strip()
            clean_desc = description.strip()

            errors = []
            if not clean_name:
                errors.append("Student Name is required.")
            elif len(clean_name) < 2:
                errors.append("Student Name must be at least 2 characters.")

            if not clean_roll:
                errors.append("Roll Number is required.")
            elif len(clean_roll) < 2:
                errors.append("Roll Number must be at least 2 characters.")

            if not clean_title:
                errors.append("Complaint Title is required.")
            elif len(clean_title) < 4:
                errors.append("Complaint Title must be at least 4 characters.")

            if not clean_desc:
                errors.append("Complaint Description is required.")
            elif len(clean_desc) < 10:
                errors.append("Complaint Description must be at least 10 characters.")

            if errors:
                for err in errors:
                    st.error(err)
            else:
                complaint_id = database.add_complaint(
                    clean_name,
                    clean_roll,
                    department,
                    category,
                    clean_title,
                    clean_desc,
                )
                st.session_state["last_submitted_complaint"] = {
                    "id": complaint_id,
                    "category": category,
                    "title": clean_title,
                }
                st.session_state["submit_form_version"] += 1
                st.rerun()


# ==========================================
# PAGE 3: TRACK COMPLAINT
# ==========================================

def render_track_page():
    """Render the Complaint Tracking page using Complaint ID lookup."""
    render_hero_banner(
        "Track Your Complaint",
        "Enter your unique Complaint ID to check real-time resolution status and submission details.",
    )

    if "prefill_track_id" in st.session_state:
        st.session_state["track_id_input"] = st.session_state.pop("prefill_track_id")

    with st.form("track_complaint_form"):
        c1, c2 = st.columns([3, 1])
        with c1:
            raw_id = st.text_input(
                "Complaint ID",
                placeholder="Enter numeric Complaint ID (e.g., 1 or #1)",
                key="track_id_input",
            )
        with c2:
            st.markdown("<div style='height: 1.75rem;'></div>", unsafe_allow_html=True)
            track_clicked = st.form_submit_button("🔍 Track Status", width="stretch")

    if track_clicked or st.session_state.get("track_id_input", "").strip():
        cleaned = st.session_state.get("track_id_input", "").strip().lstrip("#")
        if not cleaned:
            if track_clicked:
                st.warning("Please enter a Complaint ID to search.")
        elif not cleaned.isdigit() or int(cleaned) < 1:
            st.error("Invalid Complaint ID format. Please enter a positive numeric ID (e.g., 1, 2, 3).")
        else:
            complaint_id = int(cleaned)
            complaint = database.get_complaint(complaint_id)

            if complaint:
                row = {
                    "ID": complaint[0],
                    "Student Name": complaint[1],
                    "Roll Number": complaint[2],
                    "Department": complaint[3],
                    "Category": complaint[4],
                    "Title": complaint[5],
                    "Description": complaint[6],
                    "Status": complaint[7],
                }
                status = row["Status"]
                status_color = STATUS_COLORS.get(status, "#6B7280")

                st.success(f"Complaint #{complaint_id} located in records.")
                render_status_stepper(status)
                render_complaint_card(row, compact=False)

                st.markdown(
                    f"""
<div class="surface-card" style="border-left: 5px solid {status_color};">
<strong>Current Resolution Status:</strong>
<span style="color:{status_color};font-weight:800;"> {STATUS_ICONS.get(status, '')} {html.escape(status)}</span>
</div>
""",
                    unsafe_allow_html=True,
                )
            else:
                st.error(f"No complaint found with ID #{complaint_id}. Please verify your ID and try again.")
    else:
        st.info("Enter your Complaint ID above to view its live status, category, and submission details.")


# ==========================================
# PAGE 4: ADMIN DASHBOARD
# ==========================================

def render_admin_login():
    """Render the Admin Login card."""
    _, center_col, _ = st.columns([1, 1.5, 1])
    with center_col:
        st.markdown(
            """
<div class="surface-card" style="border-top: 5px solid #C8102E; text-align:center;">
<div style="font-size:2rem;">🔐</div>
<h3 style="margin:0.25rem 0;">Administrator Sign In</h3>
<p style="color:#6B7280;font-size:0.9rem;margin:0;">
Authorized staff access to manage, filter, and update student complaints.
</p>
</div>
""",
            unsafe_allow_html=True,
        )

        with st.form("admin_login_form"):
            username = st.text_input("Admin Username", placeholder="Enter admin username")
            password = st.text_input("Admin Password", type="password", placeholder="Enter admin password")
            login_btn = st.form_submit_button("🔓 Sign In to Admin Portal", width="stretch")

            if login_btn:
                if username.strip() == "admin" and password == "admin123":
                    st.session_state["admin_logged_in"] = True
                    st.session_state["admin_flash"] = ("success", "Signed in to Admin Dashboard successfully.")
                    st.rerun()
                else:
                    st.error("Invalid username or password. Please check your credentials.")


def render_admin_page():
    """Render the Admin Dashboard with search, multi-filter, details, status update, CSV export, and logout."""
    render_hero_banner(
        "Admin Complaint Control Center",
        "Review, search, filter, export, and update resolution status for all campus complaints.",
    )

    if not st.session_state.get("admin_logged_in", False):
        render_admin_login()
        return

    flash = st.session_state.pop("admin_flash", None)
    if flash:
        kind, msg = flash
        if kind == "success":
            st.success(msg)
        elif kind == "info":
            st.info(msg)

    top_l, top_r = st.columns([4, 1])
    with top_l:
        st.markdown("### 👋 Welcome, Administrator")
    with top_r:
        if st.button("🚪 Logout", key="admin_logout_btn", type="secondary", width="stretch"):
            st.session_state["admin_logged_in"] = False
            st.rerun()

    total, pending, progress, resolved = database.get_complaint_statistics()
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        render_stat_card("Total", total, "All complaints", "#0D0D10", "#F3F4F6", "📋")
    with m2:
        render_stat_card("Pending", pending, "Needs attention", STATUS_COLORS["Pending"], STATUS_BG_COLORS["Pending"], "🔴")
    with m3:
        render_stat_card("In Progress", progress, "Being resolved", STATUS_COLORS["In Progress"], STATUS_BG_COLORS["In Progress"], "🟠")
    with m4:
        render_stat_card("Resolved", resolved, "Completed", STATUS_COLORS["Resolved"], STATUS_BG_COLORS["Resolved"], "🟢")

    st.write("")
    complaints = database.get_all_complaints()
    df = complaints_to_dataframe(complaints)

    if df.empty:
        st.info("No complaints available in the database.")
        return

    st.subheader("🔎 Search & Filter Complaints")
    f1, f2, f3, f4 = st.columns([2, 1, 1, 1])
    with f1:
        search_query = st.text_input(
            "Search",
            placeholder="Search ID, name, roll, title, or description...",
            key="admin_search",
        )
    with f2:
        cat_filter = st.selectbox("Category", ["All"] + CATEGORIES, key="admin_cat_filter")
    with f3:
        existing_depts = sorted(set(DEPARTMENTS) | set(df["Department"].dropna().astype(str).tolist()))
        dept_filter = st.selectbox("Department", ["All"] + existing_depts, key="admin_dept_filter")
    with f4:
        status_filter = st.selectbox("Status", ["All"] + STATUS_OPTIONS, key="admin_status_filter")

    filtered_df = filter_complaints(
        df,
        search_query=search_query,
        category=cat_filter,
        department=dept_filter,
        status=status_filter,
    )

    info_col, csv_col = st.columns([3.5, 1.5])
    with info_col:
        st.caption(f"Displaying **{len(filtered_df)}** of **{len(df)}** total complaints.")
    with csv_col:
        export_df = filtered_df if not filtered_df.empty else df
        st.download_button(
            label="⬇️ Export Filtered CSV",
            data=export_df.to_csv(index=False).encode("utf-8"),
            file_name="amrita_admin_complaints.csv",
            mime="text/csv",
            width="stretch",
            key="admin_export_csv",
        )

    if filtered_df.empty:
        st.warning("No complaints match the selected search or filter criteria.")
        return

    st.subheader("📋 Complaints Table")
    st.dataframe(
        filtered_df,
        width="stretch",
        hide_index=True,
        column_config={
            "ID": st.column_config.NumberColumn("ID", format="#%d", width="small"),
            "Title": st.column_config.TextColumn("Title", width="medium"),
            "Description": st.column_config.TextColumn("Description", width="large"),
        },
    )

    st.divider()
    st.subheader("🛠️ Inspect Details & Update Status")

    selectable_ids = filtered_df["ID"].tolist()
    id_to_label = {
        int(row["ID"]): f"#{int(row['ID'])} — {row['Title']} ({row['Status']})"
        for _, row in filtered_df.iterrows()
    }

    selected_id = st.selectbox(
        "Select a Complaint to Inspect or Update",
        selectable_ids,
        format_func=lambda cid: id_to_label[int(cid)],
        key="admin_selected_complaint_id",
    )

    selected_row = filtered_df[filtered_df["ID"] == selected_id].iloc[0]

    detail_col, update_col = st.columns([2, 1])
    with detail_col:
        render_complaint_card(selected_row, compact=False)

    with update_col:
        with st.form("admin_status_update_form"):
            st.markdown("#### Update Status")
            current_status = str(selected_row["Status"])
            current_idx = STATUS_OPTIONS.index(current_status) if current_status in STATUS_OPTIONS else 0
            new_status = st.selectbox(
                "New Status",
                STATUS_OPTIONS,
                index=current_idx,
            )
            save_status = st.form_submit_button("✅ Save Status", width="stretch")

            if save_status:
                if new_status == current_status:
                    st.info(f"Complaint #{selected_id} is already marked as {new_status}.")
                else:
                    database.update_status(selected_id, new_status)
                    st.session_state["admin_flash"] = (
                        "success",
                        f"Complaint #{selected_id} status updated from {current_status} to {new_status}!",
                    )
                    st.rerun()


# ==========================================
# MAIN APPLICATION ENTRY POINT
# ==========================================

def main():
    """Initialize database, apply theme, and route to the active portal page."""
    database.create_table()
    inject_custom_css()

    if "nav_page" not in st.session_state:
        st.session_state["nav_page"] = "Dashboard"

    active_page = render_sidebar()

    if active_page == "Dashboard":
        render_dashboard_page()
    elif active_page == "Submit Complaint":
        render_submit_page()
    elif active_page == "Track Complaint":
        render_track_page()
    elif active_page == "Admin Dashboard":
        render_admin_page()


if __name__ == "__main__":
    main()
