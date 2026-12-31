"""UI theme styles, SVG brand marks, and HTML card builders for DocQueryAI."""

import html
from typing import Dict, List, Optional


BRAND_SVG = """
<svg width="22" height="22" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <path d="M14 2.5H7.2C5.98 2.5 5 3.48 5 4.7V19.3C5 20.52 5.98 21.5 7.2 21.5H16.8C18.02 21.5 19 20.52 19 19.3V7.5L14 2.5Z"
        stroke="white" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M13.5 2.5V8H19" stroke="white" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M8.5 12.2H15.5" stroke="white" stroke-width="1.7" stroke-linecap="round"/>
  <path d="M8.5 15.6H12.8" stroke="white" stroke-width="1.7" stroke-linecap="round"/>
  <circle cx="15.8" cy="15.8" r="1.5" fill="#A5B4FC"/>
</svg>
""".strip()

BRAND_SVG_SM = """
<svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <path d="M14 2.5H7.2C5.98 2.5 5 3.48 5 4.7V19.3C5 20.52 5.98 21.5 7.2 21.5H16.8C18.02 21.5 19 20.52 19 19.3V7.5L14 2.5Z"
        stroke="white" stroke-width="2" stroke-linejoin="round"/>
  <path d="M13.5 2.5V8H19" stroke="white" stroke-width="2" stroke-linejoin="round"/>
  <path d="M8.5 12.5H15.5" stroke="white" stroke-width="1.9" stroke-linecap="round"/>
  <path d="M8.5 16H12.8" stroke="white" stroke-width="1.9" stroke-linecap="round"/>
</svg>
""".strip()

USER_AVATAR_SVG = """
<svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <circle cx="12" cy="8.5" r="3.75" stroke="#475569" stroke-width="2"/>
  <path d="M5 19.5C5.8 15.9 8.6 14 12 14C15.4 14 18.2 15.9 19 19.5"
        stroke="#475569" stroke-width="2" stroke-linecap="round"/>
</svg>
""".strip()

DOC_ICON_SVG = """
<svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <path d="M14 2.5H7C5.9 2.5 5 3.4 5 4.5V19.5C5 20.6 5.9 21.5 7 21.5H17C18.1 21.5 19 20.6 19 19.5V7.5L14 2.5Z"
        stroke="#4F46E5" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M14 2.5V7.5H19" stroke="#4F46E5" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M8.5 13H15.5M8.5 16.5H13" stroke="#6366F1" stroke-width="1.6" stroke-linecap="round"/>
</svg>
""".strip()

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --dq-bg: #F8FAFC;
    --dq-surface: #FFFFFF;
    --dq-sidebar: #F1F5F9;
    --dq-sidebar-card: #FFFFFF;
    --dq-border: #E2E8F0;
    --dq-border-strong: #CBD5E1;
    --dq-text: #0F172A;
    --dq-text-secondary: #334155;
    --dq-muted: #64748B;
    --dq-primary: #4F46E5;
    --dq-primary-hover: #4338CA;
    --dq-primary-soft: #EEF2FF;
    --dq-primary-border: #C7D2FE;
    --dq-success: #059669;
    --dq-success-soft: #ECFDF5;
    --dq-success-border: #A7F3D0;
    --dq-warning: #B45309;
    --dq-warning-soft: #FFFBEB;
    --dq-warning-border: #FDE68A;
    --dq-danger: #DC2626;
    --dq-danger-soft: #FEF2F2;
    --dq-danger-border: #FECACA;
    --dq-shadow-xs: 0 1px 2px rgba(15, 23, 42, 0.04);
    --dq-shadow-sm: 0 2px 8px rgba(15, 23, 42, 0.05);
    --dq-shadow-md: 0 8px 24px rgba(15, 23, 42, 0.06);
    --dq-radius-sm: 8px;
    --dq-radius-md: 12px;
    --dq-radius-lg: 16px;
    --dq-font: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    --dq-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
}

/* Global typography & app canvas */
html, body, [class*="css"] {
    font-family: var(--dq-font) !important;
    color: var(--dq-text);
}

.stApp {
    background-color: var(--dq-bg);
}

/* Clean top chrome while keeping sidebar toggle accessible */
header[data-testid="stHeader"] {
    background: rgba(248, 250, 252, 0.88) !important;
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border-bottom: 1px solid rgba(226, 232, 240, 0.7);
}

[data-testid="stDecoration"] {
    display: none !important;
}

#MainMenu, footer {
    visibility: hidden;
}

[data-testid="collapsedControl"],
button[data-testid="baseButton-headerNoPadding"] {
    color: var(--dq-text-secondary) !important;
}

/* Main centered reading column */
.main .block-container,
[data-testid="stMainBlockContainer"] {
    max-width: 880px !important;
    padding-top: 2.2rem !important;
    padding-bottom: 6.5rem !important;
    padding-left: 1.5rem !important;
    padding-right: 1.5rem !important;
}

/* Sidebar shell */
section[data-testid="stSidebar"] {
    background-color: var(--dq-sidebar) !important;
    border-right: 1px solid var(--dq-border) !important;
}

section[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.25rem;
}

section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
    padding: 0.75rem 1.05rem 1.5rem 1.05rem;
}

/* Sidebar brand lockup */
.dq-brand {
    display: flex;
    align-items: center;
    gap: 0.72rem;
    padding: 0.25rem 0 0.9rem 0;
    border-bottom: 1px solid var(--dq-border);
    margin-bottom: 1rem;
}

.dq-brand-icon {
    width: 38px;
    height: 38px;
    border-radius: 11px;
    background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 4px 12px rgba(79, 70, 229, 0.25);
}

.dq-brand-text {
    display: flex;
    flex-direction: column;
    min-width: 0;
}

.dq-brand-name {
    font-size: 1.08rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--dq-text);
    line-height: 1.2;
}

.dq-brand-sub {
    font-size: 0.74rem;
    font-weight: 500;
    color: var(--dq-muted);
    margin-top: 1px;
}

/* Section eyebrow headings */
.dq-section-label {
    font-size: 0.69rem;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    color: var(--dq-muted);
    margin: 1.05rem 0 0.5rem 0;
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.dq-count-badge {
    background: var(--dq-primary-soft);
    color: var(--dq-primary);
    border: 1px solid var(--dq-primary-border);
    font-size: 0.67rem;
    font-weight: 600;
    padding: 0.08rem 0.48rem;
    border-radius: 999px;
    letter-spacing: 0;
    text-transform: none;
}

/* Status card in sidebar */
.dq-status-card {
    background: var(--dq-sidebar-card);
    border: 1px solid var(--dq-border);
    border-radius: var(--dq-radius-md);
    padding: 0.65rem 0.8rem;
    box-shadow: var(--dq-shadow-xs);
    display: flex;
    flex-direction: column;
    gap: 0.45rem;
}

.dq-status-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    font-size: 0.78rem;
}

.dq-status-key {
    color: var(--dq-muted);
    font-weight: 500;
}

.dq-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.34rem;
    font-size: 0.72rem;
    font-weight: 600;
    padding: 0.14rem 0.5rem;
    border-radius: 999px;
    white-space: nowrap;
}

.dq-dot {
    width: 6px;
    height: 6px;
    border-radius: 999px;
    display: inline-block;
    flex-shrink: 0;
}

.dq-pill-ok {
    background: var(--dq-success-soft);
    color: var(--dq-success);
    border: 1px solid var(--dq-success-border);
}
.dq-pill-ok .dq-dot { background: var(--dq-success); }

.dq-pill-warn {
    background: var(--dq-warning-soft);
    color: var(--dq-warning);
    border: 1px solid var(--dq-warning-border);
}
.dq-pill-warn .dq-dot { background: #D97706; }

.dq-pill-err {
    background: var(--dq-danger-soft);
    color: var(--dq-danger);
    border: 1px solid var(--dq-danger-border);
}
.dq-pill-err .dq-dot { background: var(--dq-danger); }

.dq-pill-info {
    background: var(--dq-primary-soft);
    color: var(--dq-primary);
    border: 1px solid var(--dq-primary-border);
}
.dq-pill-info .dq-dot { background: var(--dq-primary); }

/* Sidebar file uploader */
section[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background: var(--dq-sidebar-card);
    border-radius: var(--dq-radius-md);
}

section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
    background: var(--dq-surface) !important;
    border: 1.5px dashed var(--dq-border-strong) !important;
    border-radius: var(--dq-radius-md) !important;
    padding: 0.9rem 0.75rem !important;
    transition: border-color 0.18s ease, background-color 0.18s ease;
}

section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"]:hover {
    border-color: var(--dq-primary) !important;
    background: var(--dq-primary-soft) !important;
}

section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] button {
    border-radius: 8px !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    border: 1px solid var(--dq-border-strong) !important;
    padding: 0.25rem 0.7rem !important;
}

/* Document list cards in sidebar */
.dq-doc-list {
    display: flex;
    flex-direction: column;
    gap: 0.42rem;
    max-height: 230px;
    overflow-y: auto;
    padding-right: 2px;
    margin-bottom: 0.55rem;
}

.dq-doc-list::-webkit-scrollbar {
    width: 5px;
}

.dq-doc-list::-webkit-scrollbar-thumb {
    background: #CBD5E1;
    border-radius: 999px;
}

.dq-doc-item {
    background: var(--dq-surface);
    border: 1px solid var(--dq-border);
    border-radius: 10px;
    padding: 0.5rem 0.62rem;
    display: flex;
    align-items: center;
    gap: 0.55rem;
    box-shadow: var(--dq-shadow-xs);
    transition: border-color 0.15s ease;
}

.dq-doc-item:hover {
    border-color: var(--dq-primary-border);
}

.dq-doc-icon-wrap {
    width: 28px;
    height: 28px;
    border-radius: 7px;
    background: var(--dq-primary-soft);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.dq-doc-meta {
    min-width: 0;
    flex: 1;
}

.dq-doc-name {
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--dq-text);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    line-height: 1.25;
}

.dq-doc-sub {
    font-size: 0.69rem;
    color: var(--dq-muted);
    margin-top: 1px;
    font-family: var(--dq-mono);
}

.dq-doc-state {
    font-size: 0.64rem;
    font-weight: 600;
    padding: 0.1rem 0.38rem;
    border-radius: 999px;
    flex-shrink: 0;
}

.dq-doc-state-ready {
    background: var(--dq-success-soft);
    color: var(--dq-success);
}

.dq-doc-state-new {
    background: var(--dq-warning-soft);
    color: var(--dq-warning);
}

/* Sidebar empty docs placeholder */
.dq-empty-docs {
    background: rgba(255, 255, 255, 0.7);
    border: 1px dashed var(--dq-border-strong);
    border-radius: var(--dq-radius-md);
    padding: 0.85rem 0.75rem;
    text-align: center;
    font-size: 0.77rem;
    color: var(--dq-muted);
    margin-bottom: 0.55rem;
}

/* Sidebar index metrics strip */
.dq-stats-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.45rem;
    margin: 0.45rem 0 0.7rem 0;
}

.dq-stat-box {
    background: var(--dq-surface);
    border: 1px solid var(--dq-border);
    border-radius: 10px;
    padding: 0.48rem 0.6rem;
    text-align: center;
}

.dq-stat-val {
    font-size: 1rem;
    font-weight: 700;
    color: var(--dq-text);
    line-height: 1.15;
}

.dq-stat-lbl {
    font-size: 0.66rem;
    font-weight: 500;
    color: var(--dq-muted);
    margin-top: 2px;
}

/* Hint banner inside sidebar */
.dq-sidebar-hint {
    background: var(--dq-warning-soft);
    border: 1px solid var(--dq-warning-border);
    color: var(--dq-warning);
    border-radius: 9px;
    padding: 0.48rem 0.65rem;
    font-size: 0.74rem;
    font-weight: 500;
    line-height: 1.38;
    margin-bottom: 0.6rem;
}

/* Sidebar footer */
.dq-sidebar-footer {
    margin-top: 1.15rem;
    padding-top: 0.85rem;
    border-top: 1px solid var(--dq-border);
    font-size: 0.71rem;
    color: var(--dq-muted);
    line-height: 1.5;
}

.dq-sidebar-footer strong {
    color: var(--dq-text-secondary);
}

/* Buttons */
.stButton > button {
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 0.84rem !important;
    transition: all 0.16s ease !important;
    box-shadow: var(--dq-shadow-xs) !important;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #4F46E5 0%, #5B4EEB 100%) !important;
    border: 1px solid #4338CA !important;
    color: #FFFFFF !important;
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #4338CA 0%, #4F46E5 100%) !important;
    box-shadow: 0 4px 12px rgba(79, 70, 229, 0.28) !important;
    transform: translateY(-1px);
}

.stButton > button[kind="secondary"] {
    background: var(--dq-surface) !important;
    border: 1px solid var(--dq-border-strong) !important;
    color: var(--dq-text-secondary) !important;
}

.stButton > button[kind="secondary"]:hover {
    border-color: var(--dq-primary-border) !important;
    color: var(--dq-primary) !important;
    background: var(--dq-primary-soft) !important;
}

/* Subtle danger styling for Clear All Data button container */
.st-key-danger_btn .stButton > button,
.dq-danger-btn .stButton > button {
    background: var(--dq-surface) !important;
    border: 1px solid var(--dq-border) !important;
    color: #B91C1C !important;
}

.st-key-danger_btn .stButton > button:hover,
.dq-danger-btn .stButton > button:hover {
    background: var(--dq-danger-soft) !important;
    border-color: var(--dq-danger-border) !important;
    color: var(--dq-danger) !important;
}

/* Main top workspace header bar */
.dq-topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    padding-bottom: 0.9rem;
    margin-bottom: 1.1rem;
    border-bottom: 1px solid var(--dq-border);
}

.dq-topbar-left {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    min-width: 0;
}

.dq-topbar-icon {
    width: 32px;
    height: 32px;
    border-radius: 9px;
    background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 3px 10px rgba(79, 70, 229, 0.2);
}

.dq-topbar-title {
    font-size: 1.18rem;
    font-weight: 700;
    letter-spacing: -0.025em;
    color: var(--dq-text);
    line-height: 1.2;
}

.dq-topbar-meta {
    display: flex;
    align-items: center;
    gap: 0.45rem;
    flex-wrap: wrap;
    margin-top: 2px;
    font-size: 0.75rem;
    color: var(--dq-muted);
}

/* Compact header action button alignment */
.st-key-topbar_actions {
    display: flex;
    align-items: center;
    justify-content: flex-end;
}

/* Welcome hero (empty state) */
.dq-hero {
    text-align: center;
    max-width: 600px;
    margin: 2.2rem auto 1.6rem auto;
    padding: 0 0.5rem;
}

.dq-hero-emblem {
    width: 56px;
    height: 56px;
    border-radius: 16px;
    background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 1.05rem;
    box-shadow: 0 10px 26px rgba(79, 70, 229, 0.24);
}

.dq-hero h1 {
    font-size: 1.85rem !important;
    font-weight: 700 !important;
    letter-spacing: -0.03em !important;
    color: var(--dq-text) !important;
    margin: 0 0 0.5rem 0 !important;
    padding: 0 !important;
    line-height: 1.2 !important;
}

.dq-hero p {
    font-size: 0.96rem;
    color: var(--dq-muted);
    line-height: 1.55;
    margin: 0 auto 1rem auto;
    max-width: 500px;
}

/* 3-step onboarding strip */
.dq-steps {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 0.65rem;
    max-width: 640px;
    margin: 0 auto 1.4rem auto;
}

.dq-step-card {
    background: var(--dq-surface);
    border: 1px solid var(--dq-border);
    border-radius: var(--dq-radius-md);
    padding: 0.72rem 0.85rem;
    text-align: left;
    box-shadow: var(--dq-shadow-xs);
}

.dq-step-num {
    font-size: 0.66rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--dq-primary);
    margin-bottom: 0.22rem;
}

.dq-step-title {
    font-size: 0.83rem;
    font-weight: 600;
    color: var(--dq-text);
    line-height: 1.25;
}

.dq-step-desc {
    font-size: 0.73rem;
    color: var(--dq-muted);
    margin-top: 0.18rem;
    line-height: 1.35;
}

.dq-prompts-label {
    text-align: center;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    color: var(--dq-muted);
    margin: 1.15rem 0 0.6rem 0;
}

/* Starter prompt buttons styled as crisp suggestion cards */
.st-key-prompt_grid .stButton > button {
    background: var(--dq-surface) !important;
    border: 1px solid var(--dq-border) !important;
    border-radius: var(--dq-radius-md) !important;
    padding: 0.78rem 0.95rem !important;
    text-align: left !important;
    justify-content: flex-start !important;
    font-size: 0.83rem !important;
    font-weight: 500 !important;
    color: var(--dq-text-secondary) !important;
    line-height: 1.38 !important;
    min-height: 58px !important;
    box-shadow: var(--dq-shadow-xs) !important;
}

.st-key-prompt_grid .stButton > button:hover {
    border-color: var(--dq-primary-border) !important;
    background: var(--dq-primary-soft) !important;
    color: var(--dq-primary) !important;
    transform: translateY(-1px);
    box-shadow: var(--dq-shadow-sm) !important;
}

.st-key-prompt_grid .stButton > button p {
    text-align: left !important;
    margin: 0 !important;
}

/* Chat message rows */
[data-testid="stChatMessage"] {
    background: transparent !important;
    border: none !important;
    padding: 0.35rem 0 !important;
    gap: 0.65rem !important;
}

/* User message: ChatGPT-style right-aligned soft bubble */
.dq-user-row {
    display: flex;
    justify-content: flex-end;
    align-items: flex-end;
    gap: 0.5rem;
    margin: 0.55rem 0 0.65rem 0;
}

.dq-user-bubble {
    background: #EEF2FF;
    border: 1px solid #C7D2FE;
    color: #0F172A;
    padding: 0.72rem 1rem;
    border-radius: 18px 18px 4px 18px;
    max-width: min(76%, 600px);
    font-size: 0.93rem;
    line-height: 1.55;
    box-shadow: 0 1px 2px rgba(79, 70, 229, 0.06);
    word-wrap: break-word;
    white-space: pre-wrap;
}

.dq-avatar-user {
    width: 28px;
    height: 28px;
    border-radius: 999px;
    background: #E2E8F0;
    border: 1px solid #CBD5E1;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

/* Assistant message card styling (wrapping native st.chat_message assistant) */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
    align-items: flex-start !important;
    margin: 0.3rem 0 0.75rem 0 !important;
}

[data-testid="stChatMessageAvatarAssistant"] {
    background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%) !important;
    color: #FFFFFF !important;
    border-radius: 10px !important;
    width: 32px !important;
    height: 32px !important;
    box-shadow: 0 3px 10px rgba(79, 70, 229, 0.22);
}

[data-testid="stChatMessageAvatarAssistant"] svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

[data-testid="stChatMessageAvatarUser"] {
    background: #E2E8F0 !important;
    color: #334155 !important;
    border-radius: 999px !important;
}

[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) [data-testid="stChatMessageContent"] {
    background: var(--dq-surface);
    border: 1px solid var(--dq-border);
    border-radius: 4px 16px 16px 16px;
    padding: 0.95rem 1.18rem;
    box-shadow: var(--dq-shadow-xs);
    font-size: 0.94rem;
    line-height: 1.66;
    color: var(--dq-text);
}

[data-testid="stChatMessageContent"] p {
    line-height: 1.66;
    margin-bottom: 0.55rem;
}

[data-testid="stChatMessageContent"] p:last-child {
    margin-bottom: 0;
}

[data-testid="stChatMessageContent"] code {
    font-family: var(--dq-mono) !important;
    font-size: 0.84em;
    background: #F1F5F9;
    border: 1px solid #E2E8F0;
    padding: 0.08rem 0.32rem;
    border-radius: 5px;
}

[data-testid="stChatMessageContent"] pre {
    border-radius: 10px !important;
    border: 1px solid #E2E8F0 !important;
    background: #F8FAFC !important;
}

/* Assistant label header inside bubble */
.dq-asst-meta {
    display: flex;
    align-items: center;
    gap: 0.45rem;
    margin-bottom: 0.35rem;
}

.dq-asst-name {
    font-size: 0.78rem;
    font-weight: 700;
    color: var(--dq-text);
}

.dq-asst-model {
    font-size: 0.68rem;
    font-weight: 500;
    font-family: var(--dq-mono);
    color: var(--dq-muted);
    background: #F1F5F9;
    padding: 0.06rem 0.4rem;
    border-radius: 999px;
}

/* Expandable source references */
[data-testid="stExpander"] {
    border: 1px solid var(--dq-border) !important;
    border-radius: var(--dq-radius-md) !important;
    background: #F8FAFC !important;
    margin-top: 0.55rem !important;
    box-shadow: none !important;
    overflow: hidden;
}

[data-testid="stExpander"] summary {
    padding: 0.48rem 0.8rem !important;
    font-size: 0.8rem !important;
    font-weight: 600 !important;
    color: var(--dq-text-secondary) !important;
}

[data-testid="stExpander"] summary:hover {
    color: var(--dq-primary) !important;
    background: var(--dq-primary-soft) !important;
}

[data-testid="stExpanderDetails"] {
    padding: 0.35rem 0.75rem 0.75rem 0.75rem !important;
}

.dq-source-card {
    background: var(--dq-surface);
    border: 1px solid var(--dq-border);
    border-left: 3px solid var(--dq-primary);
    border-radius: 10px;
    padding: 0.68rem 0.82rem;
    margin-top: 0.48rem;
    box-shadow: var(--dq-shadow-xs);
}

.dq-source-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    flex-wrap: wrap;
    margin-bottom: 0.38rem;
}

.dq-source-left {
    display: flex;
    align-items: center;
    gap: 0.42rem;
    min-width: 0;
    flex-wrap: wrap;
}

.dq-source-rank {
    background: var(--dq-primary-soft);
    color: var(--dq-primary);
    font-size: 0.68rem;
    font-weight: 700;
    padding: 0.1rem 0.42rem;
    border-radius: 6px;
}

.dq-source-file {
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--dq-text);
    word-break: break-all;
}

.dq-source-chunk {
    font-size: 0.68rem;
    font-family: var(--dq-mono);
    color: var(--dq-muted);
    background: #F1F5F9;
    padding: 0.08rem 0.38rem;
    border-radius: 5px;
}

.dq-source-score {
    font-size: 0.69rem;
    font-weight: 600;
    font-family: var(--dq-mono);
    color: var(--dq-success);
    background: var(--dq-success-soft);
    border: 1px solid var(--dq-success-border);
    padding: 0.08rem 0.44rem;
    border-radius: 999px;
}

.dq-score-track {
    width: 100%;
    height: 3px;
    border-radius: 999px;
    background: #E2E8F0;
    margin-bottom: 0.45rem;
    overflow: hidden;
}

.dq-score-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #4F46E5 0%, #10B981 100%);
}

.dq-source-excerpt {
    font-size: 0.8rem;
    line-height: 1.54;
    color: var(--dq-text-secondary);
    white-space: pre-wrap;
    word-wrap: break-word;
}

/* Status widget (processing / thinking indicators) */
[data-testid="stStatusWidget"] {
    border-radius: var(--dq-radius-md) !important;
    border: 1px solid var(--dq-border) !important;
    background: var(--dq-surface) !important;
}

/* Bottom chat input container */
[data-testid="stBottom"] {
    background: linear-gradient(180deg, rgba(248, 250, 252, 0) 0%, #F8FAFC 28%) !important;
    padding-top: 0.85rem !important;
    padding-bottom: 0.9rem !important;
}

[data-testid="stBottomBlockContainer"] {
    max-width: 880px !important;
    padding-left: 1.5rem !important;
    padding-right: 1.5rem !important;
}

[data-testid="stChatInput"] {
    background: var(--dq-surface) !important;
    border: 1.5px solid var(--dq-border-strong) !important;
    border-radius: 16px !important;
    box-shadow: var(--dq-shadow-md) !important;
    transition: border-color 0.18s ease, box-shadow 0.18s ease;
}

[data-testid="stChatInput"]:focus-within {
    border-color: var(--dq-primary) !important;
    box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.12), var(--dq-shadow-md) !important;
}

[data-testid="stChatInput"] textarea {
    font-family: var(--dq-font) !important;
    font-size: 0.93rem !important;
    color: var(--dq-text) !important;
}

[data-testid="stChatInput"] button[data-testid="stChatInputSubmitButton"] {
    background: var(--dq-primary) !important;
    color: #FFFFFF !important;
    border-radius: 10px !important;
}

[data-testid="stChatInput"] button[data-testid="stChatInputSubmitButton"]:hover {
    background: var(--dq-primary-hover) !important;
}

/* Subtle footer disclaimer beneath chat input */
.dq-input-caption {
    text-align: center;
    font-size: 0.7rem;
    color: #94A3B8;
    margin-top: 0.3rem;
}

/* Compact alerts */
[data-testid="stAlert"] {
    border-radius: 10px !important;
    font-size: 0.82rem !important;
}

/* Responsive adjustments */
@media (max-width: 768px) {
    .main .block-container,
    [data-testid="stMainBlockContainer"],
    [data-testid="stBottomBlockContainer"] {
        padding-left: 0.9rem !important;
        padding-right: 0.9rem !important;
    }

    .dq-hero {
        margin-top: 1.2rem;
    }

    .dq-hero h1 {
        font-size: 1.48rem !important;
    }

    .dq-steps {
        grid-template-columns: 1fr;
        gap: 0.5rem;
    }

    .dq-user-bubble {
        max-width: 90%;
        font-size: 0.89rem;
    }

    .dq-topbar-title {
        font-size: 1.05rem;
    }
}
</style>
""".strip()


def format_file_size(num_bytes: int) -> str:
    """Format byte size into a compact human-readable label."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.1f} MB"


def render_sidebar_brand() -> str:
    """Return HTML for the DocQueryAI brand lockup in the sidebar."""
    return f"""
    <div class="dq-brand">
        <div class="dq-brand-icon">{BRAND_SVG}</div>
        <div class="dq-brand-text">
            <div class="dq-brand-name">DocQueryAI</div>
            <div class="dq-brand-sub">Private Document Intelligence</div>
        </div>
    </div>
    """


def render_status_card(
    pdf_library: Optional[str],
    ollama_available: bool,
    ollama_reachable: Optional[bool],
    model_name: str,
    embedding_name: str,
) -> str:
    """Return HTML for the compact system health card."""
    if pdf_library:
        pdf_pill = f'<span class="dq-pill dq-pill-ok"><span class="dq-dot"></span>{html.escape(pdf_library)}</span>'
    else:
        pdf_pill = '<span class="dq-pill dq-pill-err"><span class="dq-dot"></span>Missing</span>'

    if not ollama_available:
        llm_pill = '<span class="dq-pill dq-pill-err"><span class="dq-dot"></span>Not Installed</span>'
    elif ollama_reachable is True:
        llm_pill = f'<span class="dq-pill dq-pill-ok"><span class="dq-dot"></span>{html.escape(model_name)}</span>'
    elif ollama_reachable is False:
        llm_pill = '<span class="dq-pill dq-pill-warn"><span class="dq-dot"></span>Offline</span>'
    else:
        llm_pill = f'<span class="dq-pill dq-pill-info"><span class="dq-dot"></span>{html.escape(model_name)}</span>'

    emb_pill = (
        f'<span class="dq-pill dq-pill-info"><span class="dq-dot"></span>'
        f'{html.escape(embedding_name)}</span>'
    )

    return f"""
    <div class="dq-status-card">
        <div class="dq-status-row">
            <span class="dq-status-key">PDF Engine</span>
            {pdf_pill}
        </div>
        <div class="dq-status-row">
            <span class="dq-status-key">Local LLM</span>
            {llm_pill}
        </div>
        <div class="dq-status-row">
            <span class="dq-status-key">Embeddings</span>
            {emb_pill}
        </div>
    </div>
    """


def render_document_list(pdf_items: List[Dict]) -> str:
    """Return HTML for the sidebar PDF document library."""
    if not pdf_items:
        return (
            '<div class="dq-empty-docs">'
            'No PDFs uploaded yet.<br>Add documents above to begin.'
            '</div>'
        )

    rows = []
    for item in pdf_items:
        safe_name = html.escape(item["name"])
        safe_size = html.escape(item["size"])
        is_indexed = item.get("indexed", False)
        badge_cls = "dq-doc-state-ready" if is_indexed else "dq-doc-state-new"
        badge_txt = "Indexed" if is_indexed else "Pending"

        rows.append(
            f'<div class="dq-doc-item" title="{safe_name}">'
            f'  <div class="dq-doc-icon-wrap">{DOC_ICON_SVG}</div>'
            f'  <div class="dq-doc-meta">'
            f'    <div class="dq-doc-name">{safe_name}</div>'
            f'    <div class="dq-doc-sub">{safe_size}</div>'
            f'  </div>'
            f'  <span class="dq-doc-state {badge_cls}">{badge_txt}</span>'
            f'</div>'
        )

    return f'<div class="dq-doc-list">{"".join(rows)}</div>'


def render_stats_row(doc_count: int, chunk_count: int) -> str:
    """Return HTML for the sidebar indexed document and chunk counters."""
    return f"""
    <div class="dq-stats-row">
        <div class="dq-stat-box">
            <div class="dq-stat-val">{doc_count}</div>
            <div class="dq-stat-lbl">Indexed PDFs</div>
        </div>
        <div class="dq-stat-box">
            <div class="dq-stat-val">{chunk_count}</div>
            <div class="dq-stat-lbl">Text Chunks</div>
        </div>
    </div>
    """


def render_topbar_left(
    indexed_doc_count: int,
    chunk_count: int,
    ollama_available: bool,
    ollama_reachable: Optional[bool],
    model_name: str,
) -> str:
    """Return HTML for the main workspace header bar left side."""
    if chunk_count > 0:
        doc_word = "document" if indexed_doc_count == 1 else "documents"
        index_html = (
            f'<span class="dq-pill dq-pill-ok">'
            f'<span class="dq-dot"></span>'
            f'{indexed_doc_count} {doc_word} &middot; {chunk_count} chunks</span>'
        )
    else:
        index_html = (
            '<span class="dq-pill dq-pill-warn">'
            '<span class="dq-dot"></span>No documents indexed</span>'
        )

    if not ollama_available:
        model_html = '<span class="dq-pill dq-pill-err"><span class="dq-dot"></span>Ollama missing</span>'
    elif ollama_reachable is False:
        model_html = '<span class="dq-pill dq-pill-warn"><span class="dq-dot"></span>Ollama offline</span>'
    else:
        model_html = (
            f'<span class="dq-pill dq-pill-info">'
            f'<span class="dq-dot"></span>{html.escape(model_name)} &middot; Local</span>'
        )

    return f"""
    <div class="dq-topbar-left">
        <div class="dq-topbar-icon">{BRAND_SVG_SM}</div>
        <div>
            <div class="dq-topbar-title">DocQueryAI</div>
            <div class="dq-topbar-meta">{index_html}{model_html}</div>
        </div>
    </div>
    """


def render_welcome_hero(has_indexed: bool, pending_count: int) -> str:
    """Return HTML for the welcome hero and onboarding steps."""

    steps_html = ""

    if has_indexed:
        subtitle = (
            "Ask questions in natural language and get context-grounded answers "
            "with expandable source references — processed privately on your machine."
        )
    else:
        subtitle = (
            "Upload your PDF documents, generate local vector embeddings, and chat "
            "privately using Ollama and Llama 3.2 — no external API keys required."
        )

        step1_desc = (
            f"{pending_count} PDF(s) ready in library."
            if pending_count > 0
            else "Drop one or more PDFs in the sidebar."
        )

        steps_html = f"""
        <div class="dq-steps">
            <div class="dq-step-card">
                <div class="dq-step-num">Step 1</div>
                <div class="dq-step-title">Upload PDFs</div>
                <div class="dq-step-desc">{html.escape(step1_desc)}</div>
            </div>
            <div class="dq-step-card">
                <div class="dq-step-num">Step 2</div>
                <div class="dq-step-title">Process Documents</div>
                <div class="dq-step-desc">Click <strong>Process PDFs</strong> to chunk &amp; embed locally.</div>
            </div>
            <div class="dq-step-card">
                <div class="dq-step-num">Step 3</div>
                <div class="dq-step-title">Start Chatting</div>
                <div class="dq-step-desc">Ask questions and inspect exact source passages.</div>
            </div>
        </div>
        """

    hero_html = f"""
    <div class="dq-hero">
        <div class="dq-hero-emblem">{BRAND_SVG}</div>
        <h1>Chat privately with your documents</h1>
        <p>{subtitle}</p>
    </div>
    """

    return "\n".join(
        line.strip()
        for line in (hero_html + steps_html).splitlines()
        if line.strip()
    )
   


def render_user_message(content: str) -> str:
    """Return HTML for a styled right-aligned user chat bubble."""
    safe_content = html.escape(content)
    return (
        '<div class="dq-user-row">'
        f'  <div class="dq-user-bubble">{safe_content}</div>'
        f'  <div class="dq-avatar-user">{USER_AVATAR_SVG}</div>'
        '</div>'
    )


def render_assistant_header(model_name: str) -> str:
    """Return compact HTML header displayed inside assistant response bubbles."""
    return (
        '<div class="dq-asst-meta">'
        '  <span class="dq-asst-name">DocQueryAI</span>'
        f'  <span class="dq-asst-model">{html.escape(model_name)}</span>'
        '</div>'
    )


def render_source_card(index: int, source_item: Dict) -> str:
    """Return HTML for an expandable source reference card."""
    source_name = html.escape(str(source_item.get("source", "Document")))
    chunk_id = source_item.get("chunk_id")
    chunk_label = f"Chunk {int(chunk_id) + 1}" if chunk_id is not None else "Excerpt"

    score = source_item.get("score")
    score_badge = ""
    score_bar = ""
    if isinstance(score, (int, float)):
        pct = max(0, min(100, int(round(score * 100))))
        score_badge = f'<span class="dq-source-score">{pct}% match</span>'
        score_bar = (
            '<div class="dq-score-track">'
            f'  <div class="dq-score-fill" style="width: {pct}%;"></div>'
            '</div>'
        )

    raw_text = str(source_item.get("content", ""))
    preview = raw_text[:480] + "..." if len(raw_text) > 480 else raw_text
    safe_excerpt = html.escape(preview)

    return (
        '<div class="dq-source-card">'
        '<div class="dq-source-header">'
        '<div class="dq-source-left">'
        f'<span class="dq-source-rank">Source {index}</span>'
        f'<span class="dq-source-file">{source_name}</span>'
        f'<span class="dq-source-chunk">{html.escape(chunk_label)}</span>'
        '</div>'
        f'{score_badge}'
        '</div>'
        f'{score_bar}'
        f'<div class="dq-source-excerpt">{safe_excerpt}</div>'
        '</div>'
    )
