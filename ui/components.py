"""
AgriFusion Sentinel — Reusable UI Components.
Interactive charts, metric widgets, triage banners, and agronomic cards.
"""

from typing import Dict, Any, List
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


def render_hero(title: str = "AgriFusion Sentinel", subtitle: str = None, badge: str = "Production Edge Model (E1)"):
    """Renders the top application hero banner."""
    sub = subtitle or "Calibrated, explainable crop disease & stress triage powered by mobile deep learning with zero data leakage."
    st.markdown(
        f"""
        <div class="agri-hero">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 8px;">
                <div>
                    <h1>🌾 {title}</h1>
                    <p>{sub}</p>
                </div>
                <div>
                    <span class="metric-badge badge-success" style="background: rgba(255,255,255,0.2); color: #ffffff; border-color: rgba(255,255,255,0.3);">
                        ⚡ {badge}
                    </span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_triage_banner(triage: Dict[str, Any]):
    """Renders the decision-support triage status box."""
    st.markdown(
        f"""
        <div class="triage-banner" style="background-color: {triage.get('bg_color')}; border: 1px solid {triage.get('border_color')};">
            <div style="font-size: 24px; line-height: 1;">
                {'✅' if triage.get('status') == 'HIGH_CONFIDENCE' else '⚠️' if triage.get('status') == 'MODERATE_CONFIDENCE' else '🚨'}
            </div>
            <div>
                <div style="font-weight: 700; font-size: 15px; color: {triage.get('color')}; margin-bottom: 2px;">
                    {triage.get('badge')}
                </div>
                <div style="font-size: 13.5px; opacity: 0.9; line-height: 1.4;">
                    {triage.get('recommendation')}
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def plot_confidence_gauge(confidence: float) -> go.Figure:
    """Plotly gauge for calibrated probability."""
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=confidence * 100,
        number={'suffix': "%", 'font': {'size': 28, 'family': "Plus Jakarta Sans, sans-serif"}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#94a3b8"},
            'bar': {'color': "#10b981" if confidence >= 0.85 else "#f59e0b" if confidence >= 0.50 else "#ef4444"},
            'bgcolor': "rgba(148, 163, 184, 0.15)",
            'borderwidth': 0,
            'steps': [
                {'range': [0, 50], 'color': 'rgba(239, 68, 68, 0.1)'},
                {'range': [50, 85], 'color': 'rgba(245, 158, 11, 0.1)'},
                {'range': [85, 100], 'color': 'rgba(16, 185, 129, 0.1)'}
            ],
            'threshold': {
                'line': {'color': "#10b981", 'width': 3},
                'thickness': 0.8,
                'value': 85
            }
        }
    ))
    fig.update_layout(
        height=180,
        margin=dict(l=15, r=15, t=25, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#64748b", family="Plus Jakarta Sans, sans-serif")
    )
    return fig


def plot_topk_distribution(disease_topk: List[Dict[str, Any]]) -> go.Figure:
    """Horizontal bar chart showing top-5 candidate classes."""
    classes = [d["class"].replace("__", " — ").replace("_", " ") for d in reversed(disease_topk[:5])]
    probs = [d["prob"] * 100 for d in reversed(disease_topk[:5])]

    colors = ["#10b981" if i == len(probs) - 1 else "#64748b" for i in range(len(probs))]

    fig = go.Figure(go.Bar(
        x=probs,
        y=classes,
        orientation='h',
        marker=dict(color=colors, line=dict(width=0)),
        text=[f"{p:.1f}%" for p in probs],
        textposition='outside'
    ))
    fig.update_layout(
        height=220,
        margin=dict(l=10, r=40, t=10, b=10),
        xaxis=dict(title="Probability (%)", range=[0, max(max(probs) * 1.25, 20)], showgrid=True, gridcolor="rgba(148,163,184,0.15)"),
        yaxis=dict(showgrid=False),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(size=12, family="Plus Jakarta Sans, sans-serif")
    )
    return fig


def render_agronomy_protocol(agronomy: Dict[str, Any]):
    """Renders the comprehensive agricultural treatment and cultural action plan."""
    st.markdown("### 📋 Agronomic Action & Containment Protocol")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            f"""
            <div class="agri-card" style="padding: 14px 16px;">
                <span class="chip" style="background: rgba(16, 185, 129, 0.15);">Crop Host</span>
                <div style="font-size: 17px; font-weight: 700; margin-top: 4px;">{agronomy.get('crop')}</div>
            </div>
            """, unsafe_allow_html=True
        )
    with c2:
        st.markdown(
            f"""
            <div class="agri-card" style="padding: 14px 16px;">
                <span class="chip" style="background: rgba(59, 130, 246, 0.15); color: #3b82f6;">Etiology / Pathogen</span>
                <div style="font-size: 15px; font-weight: 700; margin-top: 4px;">{agronomy.get('pathogen_type')}</div>
            </div>
            """, unsafe_allow_html=True
        )
    with c3:
        sev = agronomy.get('severity', 'Moderate')
        color = "#10b981" if "Optimal" in sev else "#f59e0b" if "Moderate" in sev else "#ef4444"
        st.markdown(
            f"""
            <div class="agri-card" style="padding: 14px 16px;">
                <span class="chip" style="background: rgba(245, 158, 11, 0.15); color: {color};">Risk Severity</span>
                <div style="font-size: 17px; font-weight: 700; color: {color}; margin-top: 4px;">{sev}</div>
            </div>
            """, unsafe_allow_html=True
        )

    st.markdown(
        f"""
        <div class="agri-card" style="margin-top: 4px;">
            <strong style="color: #64748b; font-size: 12px; text-transform: uppercase;">Diagnostic Symptoms Profile</strong>
            <p style="margin: 6px 0 0 0; font-size: 14px; line-height: 1.5;">{agronomy.get('symptoms')}</p>
        </div>
        """, unsafe_allow_html=True
    )

    t1, t2, t3, t4 = st.tabs(["🌱 Cultural & Sanitation", "🍃 Organic & Bio-Control", "🧪 Targeted Chemical", "🛡️ Seasonal Prevention"])

    with t1:
        st.info(f"**Cultural Management:**\n\n{agronomy.get('cultural_actions')}")
    with t2:
        st.success(f"**Organic Solutions:**\n\n{agronomy.get('organic_remedies')}")
    with t3:
        st.warning(f"**Chemical Interventions:**\n\n{agronomy.get('chemical_treatments')}\n\n*Note: Always rotate Fungicide Resistance Action Committee (FRAC) codes to prevent resistance.*")
    with t4:
        st.markdown(f"**Field Strategy & Preventive Hygiene:**\n\n{agronomy.get('prevention')}")
