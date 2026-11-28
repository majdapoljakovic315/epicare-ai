# styles.py
import streamlit as st

def apply_styles_and_header(t: dict) -> None:
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        html, body, [class*="css"], .stMarkdown, .stButton button, .stTextInput input {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        }}

        .block-container {{
            padding-top: 2rem;
            padding-bottom: 5rem;
            max-width: 960px;
        }}

        [data-testid="stBottomBlockContainer"] {{
            max-width: 960px;
            margin-left: auto;
            margin-right: auto;
            padding-left: 1rem;
            padding-right: 1rem;
        }}

        .clinical-header {{
            background: #131C31;
            border: 1px solid #1E293B;
            border-left: 4px solid #8B5CF6;
            border-radius: 10px;
            padding: 1.15rem 1.5rem;
            margin-bottom: 1.25rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 1rem;
        }}
        .clinical-title {{
            margin: 0;
            font-size: 1.6rem;
            font-weight: 700;
            color: #F8FAFC;
            letter-spacing: -0.02em;
        }}
        .clinical-subtitle {{
            margin: 0.3rem 0 0 0;
            font-size: 0.9rem;
            color: #94A3B8;
        }}
        .status-badge {{
            background: rgba(139, 92, 246, 0.14);
            color: #C4B5FD;
            border: 1px solid rgba(139, 92, 246, 0.35);
            padding: 0.35rem 0.75rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            white-space: nowrap;
        }}

        .welcome-card {{
            background: #131C31;
            border: 1px solid #1E293B;
            border-radius: 14px;
            padding: 2rem;
            margin-top: 1rem;
            margin-bottom: 1.5rem;
        }}
        .welcome-card h2 {{
            margin-top: 0;
            color: #F8FAFC;
            font-size: 1.45rem;
        }}
        .welcome-card p {{
            color: #94A3B8;
            font-size: 0.95rem;
            line-height: 1.6;
        }}

        .emergency-card {{
            background: rgba(220, 38, 38, 0.1);
            border: 1px solid rgba(239, 68, 68, 0.35);
            border-left: 4px solid #EF4444;
            border-radius: 8px;
            padding: 0.85rem 1rem;
            font-size: 0.86rem;
            color: #FECACA;
            margin-bottom: 1rem;
        }}
        .emergency-card strong {{
            color: #FCA5A5;
            display: block;
            margin-bottom: 0.35rem;
            font-size: 0.92rem;
        }}
        .emergency-card ul {{
            margin: 0;
            padding-left: 1.15rem;
        }}
        .emergency-card li {{
            margin-bottom: 0.2rem;
        }}

        div.stButton > button {{
            border-radius: 8px;
            border: 1px solid #1E293B;
            background-color: #131C31;
            color: #E2E8F0;
            font-size: 0.88rem;
            transition: all 0.15s ease;
        }}
        div.stButton > button:hover {{
            border-color: #8B5CF6;
            background-color: #1A2540;
            color: #FFFFFF;
        }}
        </style>
        <div class="clinical-header">
            <div>
                <div class="clinical-title">EpiPomoć</div>
                <div class="clinical-subtitle">{t["header_subtitle"]}</div>
            </div>
            <div class="status-badge">{t["header_badge"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )