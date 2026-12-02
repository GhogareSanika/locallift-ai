"""LocalLift AI — Streamlit Application Entry Point."""

from __future__ import annotations

import html

import streamlit as st

from config import get_config_status
from data.sample_data import (
    DEMO_BUSINESSES,
    DEMO_CUSTOMER_MESSAGES,
    DEMO_MARKETING_PRESETS,
    DEMO_PLANNER_PRESETS,
)
from ui.components import get_svg_icon
from ui.pages import (
    render_about_page,
    render_business_profile_page,
    render_content_planner_page,
    render_customer_replies_page,
    render_dashboard_page,
    render_marketing_studio_page,
)
from ui.styles import inject_custom_css

PAGES = {
    "Dashboard": ("Dashboard", render_dashboard_page),
    "Marketing Studio": ("AI Marketing Studio", render_marketing_studio_page),
    "Customer Replies": ("Customer Reply Assistant", render_customer_replies_page),
    "Content Planner": ("7-Day Content Planner", render_content_planner_page),
    "Business Profile": ("Business Profile", render_business_profile_page),
    "About": ("About", render_about_page),
}


def init_session_state() -> None:
    """Initialize default session state with realistic sample data for fast demoing."""
    default_profile = next(iter(DEMO_BUSINESSES.values()))
    if "business_profile" not in st.session_state:
        st.session_state["business_profile"] = default_profile

    profile = st.session_state["business_profile"]
    st.session_state.setdefault("bp_name", profile.business_name)
    st.session_state.setdefault("bp_category", profile.category)
    st.session_state.setdefault("bp_description", profile.description)
    st.session_state.setdefault("bp_audience", profile.target_audience)
    st.session_state.setdefault("bp_location", profile.location)
    st.session_state.setdefault("bp_language", profile.preferred_language)
    st.session_state.setdefault("bp_tone", profile.brand_tone)

    first_mkt = next(iter(DEMO_MARKETING_PRESETS.values()))
    st.session_state.setdefault("mkt_product", first_mkt["product_or_service"])
    st.session_state.setdefault("mkt_price", first_mkt["price"])
    st.session_state.setdefault("mkt_offer", first_mkt["promotional_offer"])
    st.session_state.setdefault("mkt_objective", first_mkt["campaign_objective"])

    first_reply = next(iter(DEMO_CUSTOMER_MESSAGES.values()))
    st.session_state.setdefault("reply_inquiry_type", first_reply["inquiry_type"])
    st.session_state.setdefault("reply_customer_message", first_reply["customer_message"])
    st.session_state.setdefault("reply_known_context", first_reply["known_policies_or_context"])

    first_plan = next(iter(DEMO_PLANNER_PRESETS.values()))
    st.session_state.setdefault("plan_weekly_focus", first_plan["weekly_focus"])
    st.session_state.setdefault("plan_goal", first_plan["plan_goal"])

    st.session_state.setdefault("current_page", "Dashboard")
    st.session_state.setdefault("marketing_pack", None)
    st.session_state.setdefault("customer_reply_result", None)
    st.session_state.setdefault("content_plan", None)
    st.session_state.setdefault("recent_activity", [])


def render_sidebar() -> str:
    """Render sidebar branding, navigation menu, and active business/API status."""
    with st.sidebar:
        logo_svg = get_svg_icon("sparkles", size=19, color="#FFFFFF")
        st.markdown(
            f"""
            <div class="ll-sidebar-brand">
                <div class="ll-brand-mark">{logo_svg}</div>
                <div>
                    <div class="ll-brand-name">LocalLift AI</div>
                    <div class="ll-brand-tagline">Grow Local. Think Digital.</div>
                </div>
            </div>
            <div class="ll-nav-section-label">Workspace</div>
            """,
            unsafe_allow_html=True,
        )

        page_names = list(PAGES.keys())
        current = st.session_state.get("current_page", "Dashboard")
        if current not in page_names:
            current = "Dashboard"

        selected_page = st.radio(
            "Navigation",
            options=page_names,
            index=page_names.index(current),
            format_func=lambda key: PAGES[key][0],
            label_visibility="collapsed",
        )
        st.session_state["current_page"] = selected_page

        profile = st.session_state["business_profile"]
        status = get_config_status()
        status_badge = (
            "<span class='ll-badge ll-badge-green'>Gemini Connected</span>"
            if status.api_key_configured
            else "<span class='ll-badge ll-badge-amber'>API Key Needed</span>"
        )

        st.markdown(
            f"""
            <div class="ll-sidebar-status">
                <div class="ll-sidebar-status-label">Active Business</div>
                <div class="ll-sidebar-biz-name">{html.escape(profile.business_name)}</div>
                <div class="ll-sidebar-biz-meta">
                    {html.escape(profile.location)} &middot; {html.escape(profile.preferred_language)}
                </div>
                <div>{status_badge}</div>
                <div class="ll-sidebar-model">
                    Model: <code>{html.escape(status.model_name)}</code>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    return selected_page


def main() -> None:
    """Configure Streamlit page and route to the selected workspace view."""
    st.set_page_config(
        page_title="LocalLift AI — AI Business Growth Assistant",
        page_icon="✦",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_custom_css()
    init_session_state()
    selected_page = render_sidebar()
    _, page_renderer = PAGES[selected_page]
    page_renderer()


if __name__ == "__main__":
    main()
