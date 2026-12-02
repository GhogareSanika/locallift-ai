"""Page renderers for LocalLift AI."""

from __future__ import annotations

import csv
import html
import io
from datetime import datetime

import streamlit as st

from config import (
    BRAND_TONES,
    CAMPAIGN_OBJECTIVES,
    INQUIRY_TYPES,
    PLAN_GOALS,
    SUPPORTED_LANGUAGES,
    get_config_status,
)
from data.sample_data import (
    DEMO_BUSINESSES,
    DEMO_CUSTOMER_MESSAGES,
    DEMO_MARKETING_PRESETS,
    DEMO_PLANNER_PRESETS,
)
from models import (
    BusinessProfile,
    ContentPlan,
    CustomerReplyRequest,
    CustomerReplyResult,
    MarketingPack,
    MarketingRequest,
)
from services.gemini_service import (
    GeminiServiceError,
    generate_content_plan,
    generate_customer_reply,
    generate_marketing_pack,
)
from ui.components import (
    get_svg_icon,
    render_business_context_bar,
    render_copy_button,
    render_editable_copy_card,
    render_feature_card,
    render_metric_card,
    render_page_header,
    render_section_heading,
)


def _get_active_profile() -> BusinessProfile:
    """Return the active BusinessProfile from session state."""
    return st.session_state["business_profile"]


def _sync_profile_widget_keys(profile: BusinessProfile) -> None:
    """Synchronize Business Profile form widget keys with a BusinessProfile object."""
    st.session_state["bp_name"] = profile.business_name
    st.session_state["bp_category"] = profile.category
    st.session_state["bp_description"] = profile.description
    st.session_state["bp_audience"] = profile.target_audience
    st.session_state["bp_location"] = profile.location
    st.session_state["bp_language"] = profile.preferred_language
    st.session_state["bp_tone"] = profile.brand_tone


def _navigate_to(page_name: str) -> None:
    """Callback to switch active workspace page cleanly before rendering."""
    st.session_state["current_page"] = page_name


def _record_activity(workflow: str, summary: str, target_page: str) -> None:
    """Prepend a real session event to recent activity history."""
    history = st.session_state.setdefault("recent_activity", [])
    history.insert(
        0,
        {
            "workflow": workflow,
            "summary": summary,
            "page": target_page,
            "time": datetime.now().strftime("%I:%M %p").lstrip("0"),
        },
    )
    del history[6:]


def _apply_demo_business(selector_key: str, feedback_key: str) -> None:
    """Callback to apply the selected demo BusinessProfile."""
    demo_name = st.session_state.get(selector_key)
    if demo_name in DEMO_BUSINESSES:
        chosen = DEMO_BUSINESSES[demo_name]
        st.session_state["business_profile"] = chosen
        _sync_profile_widget_keys(chosen)
        st.session_state[feedback_key] = f"Loaded demo business profile: **{chosen.business_name}**."
        _record_activity("Business Profile", f"Switched active profile to {chosen.business_name}", "Business Profile")


def _apply_marketing_demo() -> None:
    """Callback to apply the selected Marketing Studio demo preset."""
    preset_name = st.session_state.get("mkt_demo_select")
    if preset_name in DEMO_MARKETING_PRESETS:
        preset = DEMO_MARKETING_PRESETS[preset_name]
        st.session_state["mkt_product"] = preset["product_or_service"]
        st.session_state["mkt_price"] = preset["price"]
        st.session_state["mkt_offer"] = preset["promotional_offer"]
        st.session_state["mkt_objective"] = preset["campaign_objective"]


def _apply_reply_demo() -> None:
    """Callback to apply the selected Customer Reply demo preset."""
    preset_key = st.session_state.get("reply_demo_select")
    if preset_key in DEMO_CUSTOMER_MESSAGES:
        preset = DEMO_CUSTOMER_MESSAGES[preset_key]
        st.session_state["reply_inquiry_type"] = preset["inquiry_type"]
        st.session_state["reply_customer_message"] = preset["customer_message"]
        st.session_state["reply_known_context"] = preset["known_policies_or_context"]


def _apply_planner_demo() -> None:
    """Callback to apply the selected Content Planner demo preset."""
    preset_name = st.session_state.get("plan_demo_select")
    if preset_name in DEMO_PLANNER_PRESETS:
        preset = DEMO_PLANNER_PRESETS[preset_name]
        st.session_state["plan_weekly_focus"] = preset["weekly_focus"]
        st.session_state["plan_goal"] = preset["plan_goal"]


def _render_api_warning_if_needed() -> None:
    """Display an informative setup banner when GEMINI_API_KEY is missing."""
    status = get_config_status()
    if not status.api_key_configured:
        st.warning(
            "GEMINI_API_KEY is not configured. Set GEMINI_API_KEY (and optionally GEMINI_MODEL, "
            f"currently `{status.model_name}`) in your environment or `.env` file to generate live Gemini outputs."
        )


def _build_calendar_csv(plan: ContentPlan) -> str:
    """Build a CSV string using the latest edited captions and CTAs from session state."""
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["Weekly Theme", plan.weekly_theme])
    writer.writerow([])
    writer.writerow(["Day", "Topic", "Content Type", "Caption", "Call to Action"])
    for idx, day in enumerate(plan.days):
        edited_caption = st.session_state.get(f"plan_edit_caption_{idx}", day.caption)
        edited_cta = st.session_state.get(f"plan_edit_cta_{idx}", day.call_to_action)
        writer.writerow([day.day, day.topic, day.content_type, edited_caption, edited_cta])
    return buffer.getvalue()


def _build_calendar_markdown(plan: ContentPlan) -> str:
    """Build a Markdown export using the latest edited captions and CTAs."""
    lines = [f"# 7-Day Content Plan: {plan.weekly_theme}", ""]
    for idx, day in enumerate(plan.days):
        edited_caption = st.session_state.get(f"plan_edit_caption_{idx}", day.caption)
        edited_cta = st.session_state.get(f"plan_edit_cta_{idx}", day.call_to_action)
        lines.extend(
            [
                f"## {day.day} — {day.topic}",
                f"**Format:** {day.content_type}",
                "",
                edited_caption,
                "",
                f"**Call to Action:** {edited_cta}",
                "",
                "---",
                "",
            ]
        )
    return "\n".join(lines)


def render_dashboard_page() -> None:
    """Render the main SaaS overview dashboard."""
    profile = _get_active_profile()
    status = get_config_status()

    render_page_header(
        eyebrow="Growth Workspace",
        title=f"Welcome back — {profile.business_name}",
        subtitle=(
            "LocalLift AI turns your business profile into ready-to-publish marketing campaigns, "
            "policy-safe customer replies, and a structured 7-day content calendar powered by Google Gemini."
        ),
        icon_name="dashboard",
    )

    _render_api_warning_if_needed()

    # Real status cards (strictly backed by active profile, runtime config, and real session state)
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        render_metric_card(
            "Active Business",
            profile.business_name,
            f"{profile.category} · {profile.location}",
            icon_name="store",
        )
    with m2:
        render_metric_card(
            "Brand Voice",
            profile.brand_tone,
            f"Language: {profile.preferred_language}",
            icon_name="sparkles",
        )
    with m3:
        api_label = "Connected" if status.api_key_configured else "API Key Needed"
        render_metric_card(
            "Gemini API",
            api_label,
            f"Model: {status.model_name}",
            icon_name="cpu",
        )
    with m4:
        generated_count = sum(
            [
                1 if st.session_state.get("marketing_pack") is not None else 0,
                1 if st.session_state.get("customer_reply_result") is not None else 0,
                1 if st.session_state.get("content_plan") is not None else 0,
            ]
        )
        render_metric_card(
            "Workspace Outputs",
            f"{generated_count} of 3 Ready",
            "Active drafts in this session",
            icon_name="layers",
        )

    # Three core feature cards
    render_section_heading(
        "AI Growth Workflows",
        "Choose a specialized studio tailored to your active business profile",
        icon_name="sparkles",
    )

    f1, f2, f3 = st.columns(3)
    with f1:
        render_feature_card(
            icon_name="megaphone",
            title="AI Marketing Studio",
            description=(
                "Turn any product, service, or offer into tailored Instagram captions, "
                "WhatsApp promotions, Google Business posts, hashtags, and CTAs."
            ),
            tags=["Instagram", "WhatsApp", "Google Business"],
            accent="blue",
        )
        st.button(
            "Open Marketing Studio",
            key="nav_dash_mkt",
            type="primary",
            use_container_width=True,
            on_click=_navigate_to,
            args=("Marketing Studio",),
        )

    with f2:
        render_feature_card(
            icon_name="message",
            title="Customer Reply Assistant",
            description=(
                "Draft polite, context-aware responses to enquiries, complaints, product questions, "
                "and order questions without inventing policies or order facts."
            ),
            tags=["Intent Detection", "Policy-Safe", "Verify Checklist"],
            accent="purple",
        )
        st.button(
            "Open Reply Assistant",
            key="nav_dash_reply",
            type="primary",
            use_container_width=True,
            on_click=_navigate_to,
            args=("Customer Replies",),
        )

    with f3:
        render_feature_card(
            icon_name="calendar",
            title="7-Day Content Planner",
            description=(
                "Build a structured Monday–Sunday content calendar with daily topics, formats, "
                "editable captions, calls to action, and CSV/Markdown exports."
            ),
            tags=["7-Day Grid", "Editable Captions", "CSV / MD"],
            accent="blue",
        )
        st.button(
            "Open Content Planner",
            key="nav_dash_plan",
            type="primary",
            use_container_width=True,
            on_click=_navigate_to,
            args=("Content Planner",),
        )

    # Quick Access & Recent Activity
    left_col, right_col = st.columns([1.15, 1])

    with left_col:
        render_section_heading("Quick Access", "Switch demo businesses or update profile", icon_name="store")
        with st.container(border=True):
            demo_col1, demo_col2 = st.columns([2.2, 1.1])
            with demo_col1:
                st.selectbox(
                    "Switch active demo profile for testing",
                    options=list(DEMO_BUSINESSES.keys()),
                    key="dashboard_demo_select",
                )
            with demo_col2:
                st.markdown("<div style='height: 1.7rem;'></div>", unsafe_allow_html=True)
                st.button(
                    "Load Demo",
                    use_container_width=True,
                    key="dashboard_load_demo",
                    on_click=_apply_demo_business,
                    args=("dashboard_demo_select", "dashboard_demo_feedback"),
                )
            if feedback := st.session_state.pop("dashboard_demo_feedback", None):
                st.success(feedback)

            qa1, qa2 = st.columns(2)
            with qa1:
                st.button(
                    "Edit Business Profile",
                    key="nav_dash_bp",
                    use_container_width=True,
                    on_click=_navigate_to,
                    args=("Business Profile",),
                )
            with qa2:
                st.button(
                    "About LocalLift AI",
                    key="nav_dash_about",
                    use_container_width=True,
                    on_click=_navigate_to,
                    args=("About",),
                )

    with right_col:
        render_section_heading("Recent Session Activity", "Real actions from this session", icon_name="clock")
        activity = st.session_state.get("recent_activity", [])
        if not activity:
            st.markdown(
                """
                <div class="ll-empty-state">
                    No activity recorded yet in this session.<br/>
                    Generate a marketing pack, customer reply, or weekly plan to see your recent work here.
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            for idx, entry in enumerate(activity[:3]):
                icon_svg = get_svg_icon("check_circle", size=16, color="#047857")
                st.markdown(
                    f"""
                    <div class="ll-activity-item">
                        <div class="ll-activity-left">
                            <span>{icon_svg}</span>
                            <div style="min-width:0;">
                                <div style="font-size:0.86rem; font-weight:600; color:#0F172A;">
                                    {html.escape(entry["workflow"])}
                                </div>
                                <div style="font-size:0.79rem; color:#475569;">
                                    {html.escape(entry["summary"])}
                                </div>
                            </div>
                        </div>
                        <span class="ll-badge ll-badge-slate">{html.escape(entry["time"])}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    # How LocalLift AI helps local businesses
    render_section_heading(
        "How LocalLift AI Helps Local Businesses",
        "Designed for owners, freelancers, and lean teams",
        icon_name="shield",
    )
    h1, h2, h3 = st.columns(3)
    with h1:
        st.markdown(
            f"""
            <div class="ll-info-card">
                <div style="color:#2563EB;">{get_svg_icon("clock", size=19)}</div>
                <h4>Save Hours Every Week</h4>
                <p>Enter your business details once and produce multi-channel copy and weekly schedules in seconds instead of starting from a blank page.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with h2:
        st.markdown(
            f"""
            <div class="ll-info-card">
                <div style="color:#7C3AED;">{get_svg_icon("target", size=19)}</div>
                <h4>Stay On-Brand Everywhere</h4>
                <p>Every Instagram caption, WhatsApp promo, and Google Business update automatically reflects your location, audience, language, and tone.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with h3:
        st.markdown(
            f"""
            <div class="ll-info-card">
                <div style="color:#047857;">{get_svg_icon("shield", size=19)}</div>
                <h4>Grounded &amp; Policy-Safe</h4>
                <p>Built-in grounding rules prevent invented discounts, prices, or order promises, and highlight missing facts for owner verification.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_business_profile_page() -> None:
    """Render the Business Profile configuration page."""
    render_page_header(
        eyebrow="Brand Context",
        title="Business Profile",
        subtitle=(
            "Define your local business identity once. Every caption, customer reply, and weekly "
            "content plan adapts automatically to these settings."
        ),
        icon_name="store",
    )

    profile = _get_active_profile()

    with st.container(border=True):
        st.markdown("**Quick-Load Sample Business Preset**")
        p_col1, p_col2 = st.columns([2.6, 1])
        with p_col1:
            st.selectbox(
                "Choose a sample business",
                options=list(DEMO_BUSINESSES.keys()),
                key="bp_demo_selector",
                label_visibility="collapsed",
            )
        with p_col2:
            st.button(
                "Apply Preset",
                use_container_width=True,
                key="bp_apply_preset",
                on_click=_apply_demo_business,
                args=("bp_demo_selector", "bp_demo_feedback"),
            )
        if feedback := st.session_state.pop("bp_demo_feedback", None):
            st.success(feedback)

    with st.form("business_profile_form"):
        st.markdown("**Business Details**")
        col_a, col_b = st.columns(2)
        with col_a:
            name = st.text_input(
                "Business Name *",
                key="bp_name",
                placeholder="e.g., Bloom & Hearth Bakery",
            )
            category = st.text_input(
                "Business Category *",
                key="bp_category",
                placeholder="e.g., Artisan Bakery & Café",
            )
            location = st.text_input(
                "Business Location *",
                key="bp_location",
                placeholder="e.g., Portland, Oregon",
            )
        with col_b:
            language_options = (
                SUPPORTED_LANGUAGES
                if profile.preferred_language in SUPPORTED_LANGUAGES
                else [profile.preferred_language, *SUPPORTED_LANGUAGES]
            )
            preferred_language = st.selectbox(
                "Preferred Language",
                options=language_options,
                key="bp_language",
            )
            tone_options = (
                BRAND_TONES
                if profile.brand_tone in BRAND_TONES
                else [profile.brand_tone, *BRAND_TONES]
            )
            brand_tone = st.selectbox(
                "Brand Tone",
                options=tone_options,
                key="bp_tone",
            )
            target_audience = st.text_input(
                "Target Audience *",
                key="bp_audience",
                placeholder="e.g., Remote workers, local families, weekend brunchers",
            )

        description = st.text_area(
            "Business Description *",
            key="bp_description",
            height=115,
            placeholder="Describe what you sell, what makes it special, and why local customers choose you.",
        )

        submitted = st.form_submit_button("Save Business Profile", type="primary")
        if submitted:
            fields = {
                "Business Name": name,
                "Business Category": category,
                "Business Location": location,
                "Target Audience": target_audience,
                "Business Description": description,
            }
            missing = [label for label, val in fields.items() if not val or not val.strip()]
            if missing:
                st.error(f"Please fill in all required fields: {', '.join(missing)}.")
            else:
                updated = BusinessProfile(
                    business_name=name.strip(),
                    category=category.strip(),
                    description=description.strip(),
                    target_audience=target_audience.strip(),
                    location=location.strip(),
                    preferred_language=preferred_language,
                    brand_tone=brand_tone,
                )
                st.session_state["business_profile"] = updated
                _record_activity(
                    "Business Profile",
                    f"Updated profile for {updated.business_name}",
                    "Business Profile",
                )
                st.success(f"Saved business profile for **{updated.business_name}**.")


def render_marketing_studio_page() -> None:
    """Render the AI Marketing Studio page."""
    profile = _get_active_profile()

    render_page_header(
        eyebrow="Multi-Channel Campaign Generator",
        title="AI Marketing Studio",
        subtitle=(
            "Create tailored promotional copy for Instagram, WhatsApp, and Google Business Profile "
            "grounded strictly in the details you provide."
        ),
        icon_name="megaphone",
    )

    render_business_context_bar(profile)
    _render_api_warning_if_needed()

    with st.container(border=True):
        st.markdown("**Quick-Load Demo Campaign**")
        d1, d2 = st.columns([2.6, 1])
        with d1:
            st.selectbox(
                "Choose a demo campaign",
                options=list(DEMO_MARKETING_PRESETS.keys()),
                key="mkt_demo_select",
                label_visibility="collapsed",
            )
        with d2:
            st.button(
                "Load Demo Inputs",
                use_container_width=True,
                key="mkt_load_demo",
                on_click=_apply_marketing_demo,
            )

    with st.form("marketing_studio_form"):
        st.markdown("**Campaign Inputs**")
        col1, col2 = st.columns(2)
        with col1:
            product = st.text_input(
                "Product or Service *",
                key="mkt_product",
                placeholder="e.g., Weekend Brunch Pastry Box (6 assorted pastries)",
            )
            price = st.text_input(
                "Price (Optional)",
                key="mkt_price",
                placeholder="e.g., $24 or Starting at $49",
            )
        with col2:
            objective = st.selectbox(
                "Campaign Objective",
                options=CAMPAIGN_OBJECTIVES,
                key="mkt_objective",
            )
            offer = st.text_input(
                "Promotional Offer (Optional)",
                key="mkt_offer",
                placeholder="e.g., Free coffee with pre-orders before Friday 5 PM",
            )

        generate_clicked = st.form_submit_button("Generate Marketing Content", type="primary")

    if generate_clicked:
        request = MarketingRequest(
            product_or_service=product,
            price=price,
            promotional_offer=offer,
            campaign_objective=objective,
        )
        with st.spinner("Generating campaign copy with Google Gemini..."):
            try:
                pack = generate_marketing_pack(profile, request)
                st.session_state["marketing_pack"] = pack
                st.session_state["mkt_edit_instagram"] = pack.instagram_caption
                st.session_state["mkt_edit_whatsapp"] = pack.whatsapp_message
                st.session_state["mkt_edit_gbp"] = pack.google_business_post
                st.session_state["mkt_edit_hashtags"] = " ".join(pack.hashtags)
                st.session_state["mkt_edit_ctas"] = "\n".join(pack.cta_suggestions)
                _record_activity(
                    "AI Marketing Studio",
                    f"Generated campaign for {product.strip()}",
                    "Marketing Studio",
                )
                st.success("Marketing content generated. Edit any card below before copying.")
            except GeminiServiceError as exc:
                st.error(str(exc))

    pack: MarketingPack | None = st.session_state.get("marketing_pack")
    if pack is not None:
        render_section_heading(
            "Generated Campaign Assets",
            "All fields are editable prior to copying",
            icon_name="sparkles",
        )
        left, right = st.columns(2)
        with left:
            render_editable_copy_card(
                title="Instagram Caption",
                badge_text="Social Feed",
                state_key="mkt_edit_instagram",
                height=190,
                badge_variant="purple",
                copy_label="Copy Caption",
                icon_name="instagram",
            )
            render_editable_copy_card(
                title="Google Business Post",
                badge_text="Local Search",
                state_key="mkt_edit_gbp",
                height=175,
                badge_variant="blue",
                copy_label="Copy Post",
                icon_name="map_pin",
            )
        with right:
            render_editable_copy_card(
                title="WhatsApp Promotion",
                badge_text="Direct & Broadcast",
                state_key="mkt_edit_whatsapp",
                height=190,
                badge_variant="green",
                copy_label="Copy Message",
                icon_name="whatsapp",
            )
            render_editable_copy_card(
                title="Hashtags",
                badge_text="Discovery",
                state_key="mkt_edit_hashtags",
                height=105,
                badge_variant="blue",
                copy_label="Copy Hashtags",
                icon_name="hash",
            )
            render_editable_copy_card(
                title="Call-to-Action Suggestions",
                badge_text="Conversion",
                state_key="mkt_edit_ctas",
                height=120,
                badge_variant="purple",
                copy_label="Copy CTAs",
                icon_name="target",
            )


def render_customer_replies_page() -> None:
    """Render the AI Customer Reply Assistant page."""
    profile = _get_active_profile()

    render_page_header(
        eyebrow="Policy-Safe Customer Support",
        title="Customer Reply Assistant",
        subtitle=(
            "Draft polite, context-aware responses for enquiries, complaints, and order questions. "
            "Missing policies and unverified order facts are flagged instead of invented."
        ),
        icon_name="message",
    )

    render_business_context_bar(profile)
    _render_api_warning_if_needed()

    with st.container(border=True):
        st.markdown("**Quick-Load Demo Customer Message**")
        c1, c2 = st.columns([2.6, 1])
        with c1:
            st.selectbox(
                "Choose a customer scenario",
                options=list(DEMO_CUSTOMER_MESSAGES.keys()),
                key="reply_demo_select",
                label_visibility="collapsed",
            )
        with c2:
            st.button(
                "Load Demo Message",
                use_container_width=True,
                key="reply_load_demo",
                on_click=_apply_reply_demo,
            )

    with st.form("customer_reply_form"):
        st.markdown("**Customer Message & Verified Context**")
        inquiry_type = st.selectbox(
            "Inquiry Type",
            options=INQUIRY_TYPES,
            key="reply_inquiry_type",
        )
        customer_message = st.text_area(
            "Customer Message *",
            key="reply_customer_message",
            height=135,
            placeholder="Paste the customer's DM, email, review, or WhatsApp message here...",
        )
        known_context = st.text_area(
            "Optional Verified Business Policies / Context",
            key="reply_known_context",
            height=95,
            placeholder=(
                "Optional: e.g., 'Open Tue–Sun 7 AM–3 PM. Custom orders require 48 hours notice.' "
                "Leave blank if unknown—Gemini will flag missing details for verification."
            ),
        )
        submit_reply = st.form_submit_button("Generate Reply", type="primary")

    if submit_reply:
        request = CustomerReplyRequest(
            customer_message=customer_message,
            inquiry_type=inquiry_type,
            known_policies_or_context=known_context,
        )
        with st.spinner("Drafting grounded customer reply with Google Gemini..."):
            try:
                result = generate_customer_reply(profile, request)
                st.session_state["customer_reply_result"] = result
                st.session_state["reply_edit_message"] = result.reply_message
                _record_activity(
                    "Customer Reply Assistant",
                    f"Drafted {inquiry_type.lower()} reply",
                    "Customer Replies",
                )
                st.success("Reply draft ready. Review all flagged verification items before sending.")
            except GeminiServiceError as exc:
                st.error(str(exc))

    result: CustomerReplyResult | None = st.session_state.get("customer_reply_result")
    if result is not None:
        render_section_heading(
            "Generated Support Response",
            "Verify flagged details before sending",
            icon_name="shield",
        )
        meta1, meta2 = st.columns(2)
        with meta1:
            render_metric_card(
                "Detected Customer Intent",
                result.detected_intent,
                f"Inquiry type: {inquiry_type}",
                icon_name="target",
            )
        with meta2:
            render_metric_card(
                "Tone Used",
                result.tone_used,
                f"Output language: {profile.preferred_language}",
                icon_name="message",
            )

        st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)

        render_editable_copy_card(
            title="Suggested Customer Reply",
            badge_text="Policy-Safe Draft",
            state_key="reply_edit_message",
            height=210,
            badge_variant="green",
            copy_label="Copy Reply",
            icon_name="message",
        )

        if result.missing_details_to_verify:
            items_html = "".join(
                f"<li>{html.escape(item)}</li>" for item in result.missing_details_to_verify
            )
            st.markdown(
                f"""
                <div class="ll-verify-box">
                    <div class="ll-verify-title">
                        {get_svg_icon("alert", size=17, color="#B45309")}
                        <span>Missing Details to Verify Before Sending</span>
                    </div>
                    <div class="ll-verify-note">
                        To avoid inventing policies or order details, confirm each item below before sending this reply to the customer:
                    </div>
                    <ul class="ll-verify-list">{items_html}</ul>
                </div>
                """,
                unsafe_allow_html=True,
            )


def _render_calendar_day_card(day, idx: int) -> None:
    """Render a single day card inside the 7-day calendar layout."""
    caption_key = f"plan_edit_caption_{idx}"
    cta_key = f"plan_edit_cta_{idx}"
    cap_aria = f"{day.day} Caption ({caption_key})"

    with st.container(border=True):
        st.markdown(
            f"""
            <div class="ll-day-header">
                <div style="min-width:0;">
                    <span class="ll-day-pill">{html.escape(day.day)}</span>
                    <div class="ll-day-topic">{html.escape(day.topic)}</div>
                </div>
                <span class="ll-badge ll-badge-purple">{html.escape(day.content_type)}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        edited_cap = st.text_area(
            label=cap_aria,
            key=caption_key,
            height=130,
            label_visibility="collapsed",
            help="Edit this ready-to-post caption before copying.",
        )
        st.text_input(
            label=f"Call to Action ({day.day})",
            key=cta_key,
        )

        render_copy_button(
            text_to_copy=edited_cap or "",
            widget_key=f"plan_copy_{idx}",
            button_label="Copy Caption",
            target_aria_label=cap_aria,
        )


def render_content_planner_page() -> None:
    """Render the Seven-Day Content Planner page."""
    profile = _get_active_profile()

    render_page_header(
        eyebrow="Weekly Content Calendar",
        title="7-Day Content Planner",
        subtitle=(
            "Plan a cohesive Monday–Sunday schedule with varied formats, ready-to-post captions, "
            "calls to action, and instant CSV or Markdown export."
        ),
        icon_name="calendar",
    )

    render_business_context_bar(profile)
    _render_api_warning_if_needed()

    with st.container(border=True):
        st.markdown("**Quick-Load Demo Weekly Brief**")
        p1, p2 = st.columns([2.6, 1])
        with p1:
            st.selectbox(
                "Choose a weekly planner preset",
                options=list(DEMO_PLANNER_PRESETS.keys()),
                key="plan_demo_select",
                label_visibility="collapsed",
            )
        with p2:
            st.button(
                "Load Demo Brief",
                use_container_width=True,
                key="plan_load_demo",
                on_click=_apply_planner_demo,
            )

    with st.form("content_planner_form"):
        st.markdown("**Weekly Strategy Brief**")
        plan_goal = st.selectbox(
            "Campaign Goal",
            options=PLAN_GOALS,
            key="plan_goal",
        )
        weekly_focus = st.text_area(
            "Weekly Focus *",
            key="plan_weekly_focus",
            height=95,
            placeholder="e.g., Highlight weekend brunch boxes, share behind-the-scenes baking clips, and invite local visits.",
        )
        generate_plan = st.form_submit_button("Generate Plan", type="primary")

    if generate_plan:
        with st.spinner("Building your 7-day content calendar with Google Gemini..."):
            try:
                plan = generate_content_plan(profile, weekly_focus, plan_goal)
                st.session_state["content_plan"] = plan
                for idx, day in enumerate(plan.days):
                    st.session_state[f"plan_edit_caption_{idx}"] = day.caption
                    st.session_state[f"plan_edit_cta_{idx}"] = day.call_to_action
                _record_activity(
                    "7-Day Content Planner",
                    f"Planned week: {plan.weekly_theme}",
                    "Content Planner",
                )
                st.success("7-day content plan generated. Edit any day below before copying or exporting.")
            except GeminiServiceError as exc:
                st.error(str(exc))

    plan: ContentPlan | None = st.session_state.get("content_plan")
    if plan is not None:
        st.markdown(
            f"""
            <div class="ll-theme-banner">
                <div class="ll-theme-label">Weekly Theme</div>
                <div class="ll-theme-value">{html.escape(plan.weekly_theme)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        dl1, dl2, _ = st.columns([1.2, 1.35, 2.45])
        with dl1:
            st.download_button(
                label="Download CSV",
                data=_build_calendar_csv(plan),
                file_name="locallift_7day_content_plan.csv",
                mime="text/csv",
                use_container_width=True,
            )
        with dl2:
            st.download_button(
                label="Download Markdown",
                data=_build_calendar_markdown(plan),
                file_name="locallift_7day_content_plan.md",
                mime="text/markdown",
                use_container_width=True,
            )

        render_section_heading(
            "Weekly Calendar",
            f"{len(plan.days)} scheduled posts",
            icon_name="calendar",
        )

        # Clean 2-column calendar grid
        days = plan.days
        for row_start in range(0, len(days), 2):
            row_cols = st.columns(2)
            with row_cols[0]:
                _render_calendar_day_card(days[row_start], row_start)
            if row_start + 1 < len(days):
                with row_cols[1]:
                    _render_calendar_day_card(days[row_start + 1], row_start + 1)


def render_about_page() -> None:
    """Render the About LocalLift AI overview page."""
    status = get_config_status()

    render_page_header(
        eyebrow="Product Overview",
        title="About LocalLift AI",
        subtitle=(
            "Grow Local. Think Digital. An AI business growth assistant built to give neighborhood "
            "businesses, creators, and freelancers agency-grade marketing and support workflows."
        ),
        icon_name="info",
    )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            f"""
            <div class="ll-info-card">
                <div style="color:#2563EB;">{get_svg_icon("target", size=20)}</div>
                <h4>Built for Real Local Teams</h4>
                <p>
                    Independent cafés, studios, service providers, and solo creators rarely have a dedicated
                    marketing or customer-support team. LocalLift AI keeps all brand context in one profile
                    and turns brief inputs into ready-to-publish campaigns, customer replies, and weekly plans.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
            <div class="ll-info-card">
                <div style="color:#047857;">{get_svg_icon("shield", size=20)}</div>
                <h4>Grounded &amp; Responsible AI</h4>
                <p>
                    Customer replies and promotional copy follow strict factual accuracy rules. LocalLift AI
                    never invents discounts, prices, return policies, or order statuses, and explicitly flags
                    missing details for owner verification before anything is sent.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    render_section_heading("Technology Stack", "Modern Python & Google Cloud architecture", icon_name="cpu")
    t1, t2, t3, t4 = st.columns(4)
    with t1:
        render_metric_card("Frontend", "Streamlit", "Responsive light SaaS UI", icon_name="layers")
    with t2:
        render_metric_card("AI SDK", "google-genai", "Official Python SDK + Pydantic", icon_name="cpu")
    with t3:
        render_metric_card(
            "Active Model",
            status.model_name,
            "Connected" if status.api_key_configured else "Set GEMINI_API_KEY",
            icon_name="sparkles",
        )
    with t4:
        render_metric_card("Deployment", "Cloud Run", "Containerized on port 8080", icon_name="shield")
