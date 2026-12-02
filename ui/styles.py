"""Custom CSS styles for LocalLift AI's premium light SaaS dashboard."""

from __future__ import annotations

import streamlit as st

# Crisp monochrome Lucide-style SVG data URIs used via CSS mask-image for sidebar navigation.
_NAV_ICON_DASHBOARD = (
    "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' "
    "fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E"
    "%3Crect width='7' height='9' x='3' y='3' rx='1'/%3E%3Crect width='7' height='5' x='14' y='3' rx='1'/%3E"
    "%3Crect width='7' height='9' x='14' y='12' rx='1'/%3E%3Crect width='7' height='5' x='3' y='16' rx='1'/%3E%3C/svg%3E\")"
)
_NAV_ICON_MARKETING = (
    "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' "
    "fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E"
    "%3Cpath d='m3 11 18-5v12L3 14v-3z'/%3E%3Cpath d='M11.6 16.8a3 3 0 1 1-5.8-1.6'/%3E%3C/svg%3E\")"
)
_NAV_ICON_REPLIES = (
    "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' "
    "fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E"
    "%3Cpath d='M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z'/%3E"
    "%3Cpath d='M8 10h8'/%3E%3Cpath d='M8 14h4'/%3E%3C/svg%3E\")"
)
_NAV_ICON_PLANNER = (
    "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' "
    "fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E"
    "%3Crect width='18' height='18' x='3' y='4' rx='2'/%3E%3Cpath d='M16 2v4'/%3E"
    "%3Cpath d='M8 2v4'/%3E%3Cpath d='M3 10h18'/%3E%3Cpath d='M8 14h.01'/%3E%3Cpath d='M12 14h.01'/%3E%3Cpath d='M16 14h.01'/%3E%3C/svg%3E\")"
)
_NAV_ICON_PROFILE = (
    "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' "
    "fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E"
    "%3Cpath d='m2 7 4.41-4.41A2 2 0 0 1 7.83 2h8.34a2 2 0 0 1 1.42.59L22 7'/%3E"
    "%3Cpath d='M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8'/%3E"
    "%3Cpath d='M15 22v-4a2 2 0 0 0-2-2h-2a2 2 0 0 0-2 2v4'/%3E%3Cpath d='M2 7h20'/%3E%3C/svg%3E\")"
)
_NAV_ICON_ABOUT = (
    "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' "
    "fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E"
    "%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M12 16v-4'/%3E%3Cpath d='M12 8h.01'/%3E%3C/svg%3E\")"
)

CUSTOM_CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {{
    --ll-navy: #0F172A;
    --ll-slate-700: #334155;
    --ll-slate-500: #64748B;
    --ll-blue: #2563EB;
    --ll-blue-dark: #1D4ED8;
    --ll-purple: #7C3AED;
    --ll-purple-dark: #6D28D9;
    --ll-bg: #F8FAFC;
    --ll-surface: #FFFFFF;
    --ll-border: #E2E8F0;
    --ll-border-strong: #CBD5E1;
    --ll-soft-blue: #EFF6FF;
    --ll-soft-purple: #F5F3FF;
    --ll-shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 1px 3px rgba(15, 23, 42, 0.03);
    --ll-shadow-md: 0 4px 16px rgba(15, 23, 42, 0.05), 0 1px 4px rgba(15, 23, 42, 0.03);
}}

html, body, [class*="css"] {{
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: var(--ll-navy);
}}

/* App canvas */
.stApp {{
    background-color: var(--ll-bg);
    color: var(--ll-navy);
    overflow-x: hidden;
}}

header[data-testid="stHeader"] {{
    background: rgba(248, 250, 252, 0.85);
    backdrop-filter: blur(8px);
}}

footer {{
    visibility: hidden;
}}

.block-container {{
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1180px;
}}

/* Sidebar */
[data-testid="stSidebar"] {{
    background: var(--ll-surface);
    border-right: 1px solid var(--ll-border);
}}

[data-testid="stSidebar"] .block-container {{
    padding-top: 1.15rem;
    padding-bottom: 1.5rem;
}}

.ll-sidebar-brand {{
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.25rem 0.25rem 1rem 0.25rem;
    border-bottom: 1px solid var(--ll-border);
    margin-bottom: 1rem;
}}

.ll-brand-mark {{
    width: 38px;
    height: 38px;
    border-radius: 11px;
    background: linear-gradient(135deg, #2563EB 0%, #7C3AED 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    color: #FFFFFF;
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.24);
    flex-shrink: 0;
}}

.ll-brand-name {{
    font-size: 1.05rem;
    font-weight: 700;
    color: var(--ll-navy);
    letter-spacing: -0.02em;
    line-height: 1.2;
}}

.ll-brand-tagline {{
    font-size: 0.74rem;
    color: var(--ll-slate-500);
    font-weight: 500;
    margin-top: 2px;
}}

.ll-nav-section-label {{
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #94A3B8;
    padding: 0 0.5rem;
    margin-bottom: 0.45rem;
}}

/* Sidebar st.radio transformed into clean SaaS navigation links */
[data-testid="stSidebar"] [role="radiogroup"] {{
    display: flex;
    flex-direction: column;
    gap: 0.22rem;
}}

[data-testid="stSidebar"] [role="radiogroup"] label {{
    display: flex !important;
    align-items: center !important;
    width: 100% !important;
    margin: 0 !important;
    padding: 0.56rem 0.78rem !important;
    border-radius: 10px !important;
    border: 1px solid transparent !important;
    cursor: pointer !important;
    transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease !important;
    color: #475569 !important;
}}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {{
    background-color: #F1F5F9 !important;
    color: var(--ll-navy) !important;
}}

/* Hide the default radio circle */
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child {{
    display: none !important;
}}

[data-testid="stSidebar"] [role="radiogroup"] label > div:last-child {{
    display: flex !important;
    align-items: center !important;
    gap: 0.65rem !important;
    width: 100% !important;
}}

[data-testid="stSidebar"] [role="radiogroup"] label > div:last-child p {{
    font-size: 0.89rem !important;
    font-weight: 500 !important;
    margin: 0 !important;
    line-height: 1.3 !important;
}}

/* Vector icon pseudo-element for each nav item */
[data-testid="stSidebar"] [role="radiogroup"] label > div:last-child::before {{
    content: "";
    width: 17px;
    height: 17px;
    flex-shrink: 0;
    background-color: #64748B;
    -webkit-mask-repeat: no-repeat;
    mask-repeat: no-repeat;
    -webkit-mask-position: center;
    mask-position: center;
    -webkit-mask-size: contain;
    mask-size: contain;
    transition: background-color 0.15s ease;
}}

[data-testid="stSidebar"] [role="radiogroup"] label:nth-of-type(1) > div:last-child::before {{
    -webkit-mask-image: {_NAV_ICON_DASHBOARD};
    mask-image: {_NAV_ICON_DASHBOARD};
}}
[data-testid="stSidebar"] [role="radiogroup"] label:nth-of-type(2) > div:last-child::before {{
    -webkit-mask-image: {_NAV_ICON_MARKETING};
    mask-image: {_NAV_ICON_MARKETING};
}}
[data-testid="stSidebar"] [role="radiogroup"] label:nth-of-type(3) > div:last-child::before {{
    -webkit-mask-image: {_NAV_ICON_REPLIES};
    mask-image: {_NAV_ICON_REPLIES};
}}
[data-testid="stSidebar"] [role="radiogroup"] label:nth-of-type(4) > div:last-child::before {{
    -webkit-mask-image: {_NAV_ICON_PLANNER};
    mask-image: {_NAV_ICON_PLANNER};
}}
[data-testid="stSidebar"] [role="radiogroup"] label:nth-of-type(5) > div:last-child::before {{
    -webkit-mask-image: {_NAV_ICON_PROFILE};
    mask-image: {_NAV_ICON_PROFILE};
}}
[data-testid="stSidebar"] [role="radiogroup"] label:nth-of-type(6) > div:last-child::before {{
    -webkit-mask-image: {_NAV_ICON_ABOUT};
    mask-image: {_NAV_ICON_ABOUT};
}}

/* Active navigation item highlight */
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {{
    background: linear-gradient(90deg, #EFF6FF 0%, #F5F3FF 100%) !important;
    border-color: #DBEAFE !important;
    color: var(--ll-blue-dark) !important;
    box-shadow: inset 3px 0 0 #2563EB;
}}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) > div:last-child p {{
    font-weight: 600 !important;
    color: var(--ll-blue-dark) !important;
}}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) > div:last-child::before {{
    background-color: var(--ll-blue) !important;
}}

/* Sidebar status card */
.ll-sidebar-status {{
    background: #F8FAFC;
    border: 1px solid var(--ll-border);
    border-radius: 12px;
    padding: 0.85rem 0.95rem;
    margin-top: 1.25rem;
}}

.ll-sidebar-status-label {{
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94A3B8;
    margin-bottom: 0.35rem;
}}

.ll-sidebar-biz-name {{
    font-size: 0.88rem;
    font-weight: 600;
    color: var(--ll-navy);
    line-height: 1.3;
    overflow-wrap: anywhere;
}}

.ll-sidebar-biz-meta {{
    font-size: 0.76rem;
    color: var(--ll-slate-500);
    margin-top: 2px;
    margin-bottom: 0.65rem;
}}

.ll-sidebar-model {{
    font-size: 0.74rem;
    color: var(--ll-slate-500);
    margin-top: 0.45rem;
}}

.ll-sidebar-model code {{
    background: #E2E8F0;
    color: var(--ll-navy);
    padding: 1px 6px;
    border-radius: 5px;
    font-size: 0.72rem;
}}

/* Page Header */
.ll-page-header {{
    background: var(--ll-surface);
    border: 1px solid var(--ll-border);
    border-top: 3px solid transparent;
    border-image: linear-gradient(90deg, #2563EB 0%, #7C3AED 100%) 1;
    border-radius: 14px;
    padding: 1.35rem 1.6rem;
    margin-bottom: 1.35rem;
    box-shadow: var(--ll-shadow-sm);
    position: relative;
    overflow: hidden;
}}

/* Use clean pseudo accent bar so border-radius stays crisp */
.ll-page-header-clean {{
    background: linear-gradient(135deg, #FFFFFF 0%, #FAFBFD 65%, #F5F7FF 100%);
    border: 1px solid var(--ll-border);
    border-radius: 16px;
    padding: 1.4rem 1.65rem;
    margin-bottom: 1.35rem;
    box-shadow: var(--ll-shadow-sm);
    position: relative;
    overflow: hidden;
}}

.ll-page-header-clean::before {{
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: linear-gradient(90deg, #2563EB 0%, #7C3AED 100%);
}}

.ll-page-header-top {{
    display: flex;
    align-items: flex-start;
    gap: 1rem;
}}

.ll-header-icon-box {{
    width: 42px;
    height: 42px;
    border-radius: 11px;
    background: linear-gradient(135deg, #EFF6FF 0%, #F5F3FF 100%);
    border: 1px solid #DBEAFE;
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--ll-blue);
    flex-shrink: 0;
    margin-top: 2px;
}}

.ll-eyebrow {{
    display: inline-flex;
    align-items: center;
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: var(--ll-purple-dark);
    background: var(--ll-soft-purple);
    border: 1px solid #EDE9FE;
    padding: 0.18rem 0.55rem;
    border-radius: 999px;
    margin-bottom: 0.45rem;
}}

.ll-page-title {{
    font-size: 1.48rem;
    font-weight: 700;
    color: var(--ll-navy);
    letter-spacing: -0.025em;
    line-height: 1.25;
    margin: 0 0 0.35rem 0;
}}

.ll-page-subtitle {{
    font-size: 0.92rem;
    color: var(--ll-slate-700);
    line-height: 1.55;
    margin: 0;
    max-width: 78ch;
}}

/* Section headings */
.ll-section-heading {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    margin: 1.35rem 0 0.75rem 0;
    flex-wrap: wrap;
}}

.ll-section-title {{
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 1.02rem;
    font-weight: 700;
    color: var(--ll-navy);
    letter-spacing: -0.01em;
}}

.ll-section-subtitle {{
    font-size: 0.82rem;
    color: var(--ll-slate-500);
}}

/* Business Context Strip */
.ll-context-strip {{
    background: var(--ll-surface);
    border: 1px solid var(--ll-border);
    border-radius: 12px;
    padding: 0.8rem 1.1rem;
    margin-bottom: 1.15rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    flex-wrap: wrap;
    box-shadow: var(--ll-shadow-sm);
}}

.ll-context-main {{
    display: flex;
    align-items: center;
    gap: 0.7rem;
    min-width: 0;
}}

.ll-context-icon {{
    width: 34px;
    height: 34px;
    border-radius: 9px;
    background: var(--ll-soft-blue);
    color: var(--ll-blue);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}}

.ll-context-name {{
    font-size: 0.9rem;
    font-weight: 600;
    color: var(--ll-navy);
}}

.ll-context-desc {{
    font-size: 0.79rem;
    color: var(--ll-slate-500);
}}

.ll-context-pills {{
    display: flex;
    align-items: center;
    gap: 0.45rem;
    flex-wrap: wrap;
}}

/* Badges */
.ll-badge {{
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    font-size: 0.73rem;
    font-weight: 600;
    padding: 0.22rem 0.6rem;
    border-radius: 999px;
    border: 1px solid transparent;
    white-space: nowrap;
}}

.ll-badge-blue {{
    background: #EFF6FF;
    color: #1D4ED8;
    border-color: #BFDBFE;
}}

.ll-badge-purple {{
    background: #F5F3FF;
    color: #6D28D9;
    border-color: #DDD6FE;
}}

.ll-badge-green {{
    background: #ECFDF5;
    color: #047857;
    border-color: #A7F3D0;
}}

.ll-badge-amber {{
    background: #FFFBEB;
    color: #B45309;
    border-color: #FDE68A;
}}

.ll-badge-slate {{
    background: #F1F5F9;
    color: #334155;
    border-color: #E2E8F0;
}}

/* Metric cards (only backed by real data) */
.ll-metric-card {{
    background: var(--ll-surface);
    border: 1px solid var(--ll-border);
    border-radius: 14px;
    padding: 1rem 1.15rem;
    box-shadow: var(--ll-shadow-sm);
    height: 100%;
    transition: border-color 0.16s ease, box-shadow 0.16s ease;
}}

.ll-metric-card:hover {{
    border-color: #CBD5E1;
    box-shadow: var(--ll-shadow-md);
}}

.ll-metric-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    margin-bottom: 0.45rem;
}}

.ll-metric-label {{
    font-size: 0.73rem;
    font-weight: 600;
    color: var(--ll-slate-500);
    text-transform: uppercase;
    letter-spacing: 0.05em;
}}

.ll-metric-icon {{
    color: var(--ll-blue);
    display: inline-flex;
    align-items: center;
}}

.ll-metric-value {{
    font-size: 1.12rem;
    font-weight: 700;
    color: var(--ll-navy);
    line-height: 1.3;
    margin-bottom: 0.25rem;
    overflow-wrap: anywhere;
}}

.ll-metric-sub {{
    font-size: 0.79rem;
    color: var(--ll-slate-500);
    line-height: 1.35;
    overflow-wrap: anywhere;
}}

/* Feature cards on Dashboard */
.ll-feature-card {{
    background: var(--ll-surface);
    border: 1px solid var(--ll-border);
    border-radius: 16px;
    padding: 1.25rem 1.3rem;
    box-shadow: var(--ll-shadow-sm);
    margin-bottom: 0.6rem;
    transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
    min-height: 196px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}}

.ll-feature-card:hover {{
    transform: translateY(-2px);
    box-shadow: var(--ll-shadow-md);
    border-color: #BFDBFE;
}}

.ll-feature-icon {{
    width: 40px;
    height: 40px;
    border-radius: 10px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 0.85rem;
}}

.ll-feature-icon.blue {{
    background: #EFF6FF;
    color: #2563EB;
    border: 1px solid #DBEAFE;
}}

.ll-feature-icon.purple {{
    background: #F5F3FF;
    color: #7C3AED;
    border: 1px solid #EDE9FE;
}}

.ll-feature-title {{
    font-size: 1.02rem;
    font-weight: 700;
    color: var(--ll-navy);
    margin: 0 0 0.4rem 0;
}}

.ll-feature-desc {{
    font-size: 0.86rem;
    color: var(--ll-slate-700);
    line-height: 1.5;
    margin: 0 0 0.75rem 0;
}}

.ll-feature-tags {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
}}

/* Output & verification cards */
.ll-card-header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    margin-bottom: 0.65rem;
    flex-wrap: wrap;
}}

.ll-card-title {{
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 0.96rem;
    font-weight: 700;
    color: var(--ll-navy);
}}

.ll-card-title-icon {{
    display: inline-flex;
    align-items: center;
    color: var(--ll-blue);
}}

/* Verification alert card */
.ll-verify-box {{
    background: #FFFBEB;
    border: 1px solid #FDE68A;
    border-left: 4px solid #D97706;
    border-radius: 12px;
    padding: 1rem 1.15rem;
    margin-top: 0.5rem;
}}

.ll-verify-title {{
    display: flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 0.93rem;
    font-weight: 700;
    color: #92400E;
    margin-bottom: 0.3rem;
}}

.ll-verify-note {{
    font-size: 0.83rem;
    color: #92400E;
    margin-bottom: 0.6rem;
}}

.ll-verify-list {{
    margin: 0;
    padding-left: 1.2rem;
    color: #78350F;
    font-size: 0.86rem;
    line-height: 1.55;
}}

/* Weekly theme banner */
.ll-theme-banner {{
    background: linear-gradient(135deg, #EFF6FF 0%, #F5F3FF 100%);
    border: 1px solid #DBEAFE;
    border-radius: 14px;
    padding: 1rem 1.25rem;
    margin-bottom: 1rem;
}}

.ll-theme-label {{
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: var(--ll-purple-dark);
    margin-bottom: 0.2rem;
}}

.ll-theme-value {{
    font-size: 1.08rem;
    font-weight: 700;
    color: var(--ll-navy);
}}

/* Calendar Day Header */
.ll-day-header {{
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 0.65rem;
    margin-bottom: 0.65rem;
    flex-wrap: wrap;
}}

.ll-day-pill {{
    display: inline-block;
    font-size: 0.71rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--ll-blue-dark);
    background: var(--ll-soft-blue);
    border: 1px solid #DBEAFE;
    border-radius: 6px;
    padding: 0.16rem 0.5rem;
    margin-bottom: 0.3rem;
}}

.ll-day-topic {{
    font-size: 0.96rem;
    font-weight: 700;
    color: var(--ll-navy);
    line-height: 1.35;
}}

/* Activity & Info Cards */
.ll-info-card {{
    background: var(--ll-surface);
    border: 1px solid var(--ll-border);
    border-radius: 14px;
    padding: 1.1rem 1.2rem;
    box-shadow: var(--ll-shadow-sm);
    height: 100%;
}}

.ll-info-card h4 {{
    font-size: 0.94rem;
    font-weight: 700;
    color: var(--ll-navy);
    margin: 0.55rem 0 0.3rem 0;
}}

.ll-info-card p {{
    font-size: 0.84rem;
    color: var(--ll-slate-700);
    line-height: 1.5;
    margin: 0;
}}

.ll-activity-item {{
    background: var(--ll-surface);
    border: 1px solid var(--ll-border);
    border-radius: 12px;
    padding: 0.85rem 1rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    margin-bottom: 0.55rem;
    flex-wrap: wrap;
}}

.ll-activity-left {{
    display: flex;
    align-items: center;
    gap: 0.75rem;
    min-width: 0;
}}

.ll-empty-state {{
    background: var(--ll-surface);
    border: 1px dashed #CBD5E1;
    border-radius: 14px;
    padding: 1.25rem;
    text-align: center;
    color: var(--ll-slate-500);
    font-size: 0.87rem;
}}

/* Streamlit container[border=True] & forms */
div[data-testid="stVerticalBlockBorderWrapper"] {{
    background-color: var(--ll-surface);
    border-color: var(--ll-border) !important;
    border-radius: 14px !important;
    box-shadow: var(--ll-shadow-sm);
}}

div[data-testid="stForm"] {{
    background-color: var(--ll-surface);
    border: 1px solid var(--ll-border) !important;
    border-radius: 16px !important;
    padding: 1.25rem 1.35rem !important;
    box-shadow: var(--ll-shadow-sm);
}}

/* Buttons */
.stButton > button[kind="primary"],
.stFormSubmitButton > button[kind="primary"] {{
    background: linear-gradient(135deg, #2563EB 0%, #6D28D9 100%) !important;
    border: none !important;
    color: #FFFFFF !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    border-radius: 10px !important;
    padding: 0.56rem 1.25rem !important;
    box-shadow: 0 3px 10px rgba(37, 99, 235, 0.22) !important;
    transition: transform 0.14s ease, box-shadow 0.14s ease, opacity 0.14s ease !important;
}}

.stButton > button[kind="primary"]:hover,
.stFormSubmitButton > button[kind="primary"]:hover {{
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 16px rgba(109, 40, 217, 0.28) !important;
}}

.stButton > button[kind="secondary"],
.stDownloadButton > button {{
    border-radius: 10px !important;
    border: 1px solid var(--ll-border-strong) !important;
    background: var(--ll-surface) !important;
    color: var(--ll-navy) !important;
    font-weight: 600 !important;
    font-size: 0.86rem !important;
    transition: background-color 0.14s ease, border-color 0.14s ease !important;
}}

.stButton > button[kind="secondary"]:hover,
.stDownloadButton > button:hover {{
    background: #F8FAFC !important;
    border-color: #94A3B8 !important;
    color: var(--ll-blue-dark) !important;
}}

/* Inputs & Textareas */
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div,
div[data-baseweb="select"] > div {{
    border-radius: 10px !important;
    border-color: var(--ll-border-strong) !important;
    background-color: #FFFFFF !important;
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}}

div[data-baseweb="input"] > div:focus-within,
div[data-baseweb="textarea"] > div:focus-within,
div[data-baseweb="select"] > div:focus-within {{
    border-color: var(--ll-blue) !important;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12) !important;
}}

label[data-testid="stWidgetLabel"] p {{
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    color: #1E293B !important;
}}

/* Responsive layout rules */
@media (max-width: 1024px) {{
    .block-container {{
        padding-left: 1.25rem;
        padding-right: 1.25rem;
    }}
    .ll-feature-card {{
        min-height: auto;
    }}
}}

@media (max-width: 768px) {{
    .block-container {{
        padding-left: 0.9rem;
        padding-right: 0.9rem;
        padding-top: 1rem;
    }}
    .ll-page-header-clean {{
        padding: 1.1rem 1.15rem;
    }}
    .ll-page-title {{
        font-size: 1.25rem;
    }}
    .ll-context-strip {{
        padding: 0.75rem 0.9rem;
    }}
    div[data-testid="stForm"] {{
        padding: 1rem !important;
    }}
}}
</style>
"""


def inject_custom_css() -> None:
    """Inject global custom CSS into the Streamlit application."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
