"""
AgriFusion Sentinel — UI Theme & Styling Tokens.
Provides modern, accessible, clean SaaS styling tokens and CSS overrides.
"""

import streamlit as st

def apply_custom_theme():
    """Inject modern styling overrides into the Streamlit session."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        code, pre, .mono {
            font-family: 'JetBrains Mono', monospace;
        }

        /* Hero Banner */
        .agri-hero {
            background: linear-gradient(135deg, rgba(6, 95, 70, 0.95) 0%, rgba(4, 120, 87, 0.85) 60%, rgba(16, 185, 129, 0.75) 100%);
            color: #ffffff !important;
            padding: 28px 36px;
            border-radius: 16px;
            margin-bottom: 24px;
            border: 1px solid rgba(255, 255, 255, 0.15);
            box-shadow: 0 10px 25px -5px rgba(6, 95, 70, 0.3), 0 8px 10px -6px rgba(6, 95, 70, 0.2);
        }
        .agri-hero h1 {
            color: #ffffff !important;
            margin: 0 0 6px 0 !important;
            font-size: 28px !important;
            font-weight: 800 !important;
            letter-spacing: -0.02em;
        }
        .agri-hero p {
            color: #ecfdf5 !important;
            font-size: 15px !important;
            margin: 0 !important;
            opacity: 0.95;
            line-height: 1.5;
        }

        /* Metric & Feature Cards */
        .agri-card {
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(148, 163, 184, 0.2);
            border-radius: 14px;
            padding: 20px;
            margin-bottom: 16px;
            transition: all 0.2s ease-in-out;
        }
        .agri-card:hover {
            border-color: rgba(16, 185, 129, 0.4);
            box-shadow: 0 6px 16px -2px rgba(16, 185, 129, 0.08);
        }

        .metric-badge {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 4px 12px;
            border-radius: 9999px;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 0.02em;
        }
        .badge-success {
            background-color: rgba(16, 185, 129, 0.15);
            color: #10b981;
            border: 1px solid rgba(16, 185, 129, 0.3);
        }
        .badge-warning {
            background-color: rgba(245, 158, 11, 0.15);
            color: #f59e0b;
            border: 1px solid rgba(245, 158, 11, 0.3);
        }
        .badge-danger {
            background-color: rgba(239, 68, 68, 0.15);
            color: #ef4444;
            border: 1px solid rgba(239, 68, 68, 0.3);
        }
        .badge-neutral {
            background-color: rgba(148, 163, 184, 0.15);
            color: #94a3b8;
            border: 1px solid rgba(148, 163, 184, 0.3);
        }

        /* Triage Box */
        .triage-banner {
            border-radius: 12px;
            padding: 16px 20px;
            margin-bottom: 20px;
            display: flex;
            align-items: flex-start;
            gap: 14px;
        }

        /* Micro Pill */
        .chip {
            display: inline-block;
            padding: 2px 8px;
            border-radius: 6px;
            font-size: 11px;
            font-weight: 600;
            background: rgba(16, 185, 129, 0.1);
            color: #10b981;
            margin-right: 4px;
        }

        /* Responsive columns adjustments */
        @media (max-width: 768px) {
            .agri-hero {
                padding: 20px;
            }
            .agri-hero h1 {
                font-size: 22px !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )
