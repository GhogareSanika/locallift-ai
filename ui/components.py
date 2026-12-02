"""Reusable UI components and crisp vector icons for LocalLift AI."""

from __future__ import annotations

import html
import json

import streamlit as st
import streamlit.components.v1 as components

from models import BusinessProfile

_SVG_PATHS: dict[str, str] = {
    "sparkles": (
        '<path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21'
        'l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/>'
        '<path d="M5 3v4"/><path d="M19 17v4"/><path d="M3 5h4"/><path d="M17 19h4"/>'
    ),
    "dashboard": (
        '<rect width="7" height="9" x="3" y="3" rx="1"/>'
        '<rect width="7" height="5" x="14" y="3" rx="1"/>'
        '<rect width="7" height="9" x="14" y="12" rx="1"/>'
        '<rect width="7" height="5" x="3" y="16" rx="1"/>'
    ),
    "megaphone": (
        '<path d="m3 11 18-5v12L3 14v-3z"/>'
        '<path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/>'
    ),
    "message": (
        '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>'
        '<path d="M8 10h8"/><path d="M8 14h4"/>'
    ),
    "calendar": (
        '<rect width="18" height="18" x="3" y="4" rx="2"/>'
        '<path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>'
        '<path d="M8 14h.01"/><path d="M12 14h.01"/><path d="M16 14h.01"/>'
    ),
    "store": (
        '<path d="m2 7 4.41-4.41A2 2 0 0 1 7.83 2h8.34a2 2 0 0 1 1.42.59L22 7"/>'
        '<path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/>'
        '<path d="M15 22v-4a2 2 0 0 0-2-2h-2a2 2 0 0 0-2 2v4"/>'
        '<path d="M2 7h20"/>'
    ),
    "info": (
        '<circle cx="12" cy="12" r="10"/>'
        '<path d="M12 16v-4"/><path d="M12 8h.01"/>'
    ),
    "instagram": (
        '<rect width="20" height="20" x="2" y="2" rx="5" ry="5"/>'
        '<path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/>'
        '<line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/>'
    ),
    "whatsapp": (
        '<path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21'
        'l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/>'
    ),
    "map_pin": (
        '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/>'
        '<circle cx="12" cy="10" r="3"/>'
    ),
    "hash": (
        '<line x1="4" x2="20" y1="9" y2="9"/>'
        '<line x1="4" x2="20" y1="15" y2="15"/>'
        '<line x1="10" x2="8" y1="3" y2="21"/>'
        '<line x1="16" x2="14" y1="3" y2="21"/>'
    ),
    "target": (
        '<circle cx="12" cy="12" r="10"/>'
        '<circle cx="12" cy="12" r="6"/>'
        '<circle cx="12" cy="12" r="2"/>'
    ),
    "shield": (
        '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>'
        '<path d="m9 12 2 2 4-4"/>'
    ),
    "alert": (
        '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/>'
        '<path d="M12 9v4"/><path d="M12 17h.01"/>'
    ),
    "clock": (
        '<circle cx="12" cy="12" r="10"/>'
        '<polyline points="12 6 12 12 16 14"/>'
    ),
    "cpu": (
        '<rect x="4" y="4" width="16" height="16" rx="2"/>'
        '<rect x="9" y="9" width="6" height="6"/>'
        '<path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/>'
        '<path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/>'
    ),
    "layers": (
        '<polygon points="12 2 2 7 12 12 22 7 12 2"/>'
        '<polyline points="2 17 12 22 22 17"/>'
        '<polyline points="2 12 12 17 22 12"/>'
    ),
    "check_circle": (
        '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/>'
        '<polyline points="22 4 12 14.01 9 11.01"/>'
    ),
}


def get_svg_icon(name: str, size: int = 18, color: str = "currentColor") -> str:
    """Return an inline Lucide-style SVG icon string."""
    paths = _SVG_PATHS.get(name, _SVG_PATHS["sparkles"])
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{html.escape(color)}" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        f"{paths}</svg>"
    )


def render_page_header(
    eyebrow: str,
    title: str,
    subtitle: str,
    icon_name: str = "sparkles",
) -> None:
    """Render a clean SaaS page header with subtle top gradient accent and vector icon."""
    icon_svg = get_svg_icon(icon_name, size=20)
    st.markdown(
        f"""
        <div class="ll-page-header-clean">
            <div class="ll-page-header-top">
                <div class="ll-header-icon-box">{icon_svg}</div>
                <div style="min-width:0;">
                    <span class="ll-eyebrow">{html.escape(eyebrow)}</span>
                    <h1 class="ll-page-title">{html.escape(title)}</h1>
                    <p class="ll-page-subtitle">{html.escape(subtitle)}</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_hero(eyebrow: str, title: str, subtitle: str) -> None:
    """Backward-compatible wrapper for render_page_header."""
    render_page_header(eyebrow=eyebrow, title=title, subtitle=subtitle, icon_name="sparkles")


def render_section_heading(title: str, subtitle: str = "", icon_name: str = "layers") -> None:
    """Render a clean section title with optional right-aligned context note."""
    icon_svg = get_svg_icon(icon_name, size=17, color="#2563EB")
    sub_html = f'<span class="ll-section-subtitle">{html.escape(subtitle)}</span>' if subtitle else ""
    st.markdown(
        f"""
        <div class="ll-section-heading">
            <div class="ll-section-title">{icon_svg}<span>{html.escape(title)}</span></div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_business_context_bar(profile: BusinessProfile) -> None:
    """Display the active business profile details neatly at the top of a workflow."""
    icon_svg = get_svg_icon("store", size=17)
    st.markdown(
        f"""
        <div class="ll-context-strip">
            <div class="ll-context-main">
                <div class="ll-context-icon">{icon_svg}</div>
                <div style="min-width:0;">
                    <div class="ll-context-name">{html.escape(profile.business_name)}</div>
                    <div class="ll-context-desc">
                        {html.escape(profile.category)} &middot; {html.escape(profile.location)}
                    </div>
                </div>
            </div>
            <div class="ll-context-pills">
                <span class="ll-badge ll-badge-blue">Tone: {html.escape(profile.brand_tone)}</span>
                <span class="ll-badge ll-badge-purple">Language: {html.escape(profile.preferred_language)}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metric_card(
    label: str,
    value: str,
    subtext: str = "",
    icon_name: str = "check_circle",
) -> None:
    """Render a clean status/metric card backed strictly by real application state."""
    icon_svg = get_svg_icon(icon_name, size=16)
    st.markdown(
        f"""
        <div class="ll-metric-card">
            <div class="ll-metric-top">
                <span class="ll-metric-label">{html.escape(label)}</span>
                <span class="ll-metric-icon">{icon_svg}</span>
            </div>
            <div class="ll-metric-value">{html.escape(value)}</div>
            <div class="ll-metric-sub">{html.escape(subtext)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_card(label: str, value: str, subtext: str = "") -> None:
    """Backward-compatible wrapper for render_metric_card."""
    render_metric_card(label=label, value=value, subtext=subtext)


def render_feature_card(
    icon_name: str,
    title: str,
    description: str,
    tags: list[str],
    accent: str = "blue",
) -> None:
    """Render a polished Dashboard feature card with vector icon and capability pills."""
    icon_svg = get_svg_icon(icon_name, size=20)
    icon_class = "ll-feature-icon purple" if accent == "purple" else "ll-feature-icon blue"
    tags_html = "".join(
        f'<span class="ll-badge ll-badge-slate">{html.escape(tag)}</span>' for tag in tags
    )
    st.markdown(
        f"""
        <div class="ll-feature-card">
            <div>
                <div class="{icon_class}">{icon_svg}</div>
                <h3 class="ll-feature-title">{html.escape(title)}</h3>
                <p class="ll-feature-desc">{html.escape(description)}</p>
            </div>
            <div class="ll-feature-tags">{tags_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_copy_button(
    text_to_copy: str,
    widget_key: str,
    button_label: str = "Copy Text",
    target_aria_label: str = "",
) -> None:
    """Render a one-click clipboard copy button with vector icon, fallback, and live-edit sync."""
    safe_key = json.dumps(widget_key)
    safe_fallback = json.dumps(text_to_copy)
    safe_aria = json.dumps(target_aria_label)
    safe_label = html.escape(button_label)

    component_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            * {{ box-sizing: border-box; margin: 0; padding: 0; }}
            body {{
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
                background: transparent;
                display: flex;
                align-items: center;
            }}
            .copy-btn {{
                display: inline-flex;
                align-items: center;
                gap: 6px;
                padding: 7px 13px;
                font-size: 12.5px;
                font-weight: 600;
                color: #1D4ED8;
                background: #EFF6FF;
                border: 1px solid #BFDBFE;
                border-radius: 9px;
                cursor: pointer;
                transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
            }}
            .copy-btn:hover {{
                background: #DBEAFE;
                border-color: #93C5FD;
            }}
            .copy-btn.copied {{
                color: #047857;
                background: #ECFDF5;
                border-color: #A7F3D0;
            }}
            .copy-btn svg {{
                flex-shrink: 0;
            }}
        </style>
    </head>
    <body>
        <button id="btn" class="copy-btn" type="button" aria-label="{safe_label}">
            <svg id="ico-copy" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <rect width="14" height="14" x="8" y="8" rx="2" ry="2"></rect>
                <path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"></path>
            </svg>
            <svg id="ico-check" style="display:none;" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <polyline points="20 6 9 17 4 12"></polyline>
            </svg>
            <span id="lbl">{safe_label}</span>
        </button>
        <script>
            const storageKey = "locallift_copied_" + {safe_key};
            const fallbackText = {safe_fallback};
            const targetAria = {safe_aria};
            const defaultLabel = {json.dumps(button_label)};
            const btn = document.getElementById("btn");
            const lbl = document.getElementById("lbl");
            const icoCopy = document.getElementById("ico-copy");
            const icoCheck = document.getElementById("ico-check");

            function showCopiedState() {{
                btn.classList.add("copied");
                icoCopy.style.display = "none";
                icoCheck.style.display = "inline";
                lbl.textContent = "Copied to clipboard";
                setTimeout(() => {{
                    btn.classList.remove("copied");
                    icoCopy.style.display = "inline";
                    icoCheck.style.display = "none";
                    lbl.textContent = defaultLabel;
                }}, 2200);
            }}

            try {{
                const lastCopied = Number(window.sessionStorage.getItem(storageKey) || "0");
                if (Date.now() - lastCopied < 2000) {{
                    showCopiedState();
                }}
            }} catch (e) {{}}

            function resolveCurrentText() {{
                if (targetAria) {{
                    try {{
                        const areas = window.parent.document.querySelectorAll("textarea");
                        for (const area of areas) {{
                            if (area.getAttribute("aria-label") === targetAria) {{
                                return area.value;
                            }}
                        }}
                    }} catch (e) {{}}
                }}
                return fallbackText;
            }}

            async function copyText(text) {{
                if (navigator.clipboard && window.isSecureContext) {{
                    try {{
                        await navigator.clipboard.writeText(text);
                        return true;
                    }} catch (e) {{}}
                }}
                const helper = document.createElement("textarea");
                helper.value = text;
                helper.style.position = "fixed";
                helper.style.opacity = "0";
                document.body.appendChild(helper);
                helper.focus();
                helper.select();
                let ok = false;
                try {{
                    ok = document.execCommand("copy");
                }} catch (e) {{
                    ok = false;
                }}
                document.body.removeChild(helper);
                return ok;
            }}

            btn.addEventListener("click", async () => {{
                const text = resolveCurrentText();
                const ok = await copyText(text);
                if (ok) {{
                    try {{
                        window.sessionStorage.setItem(storageKey, String(Date.now()));
                    }} catch (e) {{}}
                    showCopiedState();
                }} else {{
                    lbl.textContent = "Press Ctrl+C to copy";
                }}
            }});
        </script>
    </body>
    </html>
    """
    components.html(component_html, height=40)


def render_editable_copy_card(
    title: str,
    badge_text: str,
    state_key: str,
    height: int = 160,
    badge_variant: str = "blue",
    help_text: str = "Edit the text below before copying if you want to tweak details.",
    copy_label: str = "Copy Content",
    icon_name: str = "sparkles",
) -> str:
    """Render an elevated card with vector icon, editable text area, and copy button."""
    badge_class = f"ll-badge ll-badge-{badge_variant}"
    aria_label = f"{title} ({state_key})"
    current_value = st.session_state.get(state_key, "")
    icon_svg = get_svg_icon(icon_name, size=17)

    with st.container(border=True):
        st.markdown(
            f"""
            <div class="ll-card-header">
                <div class="ll-card-title">
                    <span class="ll-card-title-icon">{icon_svg}</span>
                    <span>{html.escape(title)}</span>
                </div>
                <span class="{badge_class}">{html.escape(badge_text)}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        edited = st.text_area(
            label=aria_label,
            key=state_key,
            height=height,
            help=help_text,
            label_visibility="collapsed",
        )
        col_btn, col_hint = st.columns([1.4, 2.6])
        with col_btn:
            render_copy_button(
                text_to_copy=edited if edited is not None else current_value,
                widget_key=state_key,
                button_label=copy_label,
                target_aria_label=aria_label,
            )
        with col_hint:
            st.caption("Editable draft — edits are copied automatically.")

    return edited
