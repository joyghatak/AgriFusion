"""
AgriFusion Sentinel — Agronomic Diagnostic Report Exporter.
Generates printable clinical-style agronomic assessment reports,
JSON telemetry packages, and batch CSV logs for field management.
"""

import json
from datetime import datetime
from typing import Dict, Any, List
import pandas as pd


def generate_html_report(
    diagnosis: Dict[str, Any],
    agronomy: Dict[str, Any],
    sample_name: str = "Specimen-01"
) -> str:
    """Generate a printable HTML clinical diagnostic assessment sheet."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    top_pred = diagnosis["disease_topk"][0]
    triage = diagnosis.get("triage", {})
    confidence_pct = f"{top_pred['prob'] * 100:.1f}%"
    temp = diagnosis.get("temperature", 0.672)

    topk_rows = ""
    for idx, d in enumerate(diagnosis.get("disease_topk", [])[:5], start=1):
        topk_rows += f"""
        <tr>
            <td style="padding: 8px 12px; border-bottom: 1px solid #e2e8f0;">#{idx}</td>
            <td style="padding: 8px 12px; border-bottom: 1px solid #e2e8f0; font-weight: 500;">{d['class'].replace('__', ' — ').replace('_', ' ')}</td>
            <td style="padding: 8px 12px; border-bottom: 1px solid #e2e8f0; text-align: right; font-weight: 600;">{d['prob']*100:.2f}%</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>AgriFusion Sentinel — Diagnostic Report ({sample_name})</title>
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
                color: #1e293b;
                line-height: 1.5;
                padding: 40px;
                background-color: #f8fafc;
            }}
            .container {{
                max-width: 800px;
                margin: 0 auto;
                background: #ffffff;
                border-radius: 12px;
                padding: 32px 40px;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
                border: 1px solid #e2e8f0;
            }}
            .header {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                border-bottom: 2px solid #10b981;
                padding-bottom: 16px;
                margin-bottom: 24px;
            }}
            .header h1 {{
                margin: 0;
                font-size: 24px;
                color: #065f46;
            }}
            .header .meta {{
                font-size: 13px;
                color: #64748b;
                text-align: right;
            }}
            .triage-card {{
                background-color: {triage.get('bg_color', '#f1f5f9')};
                border-left: 6px solid {triage.get('color', '#10b981')};
                padding: 16px 20px;
                border-radius: 6px;
                margin-bottom: 24px;
            }}
            .triage-badge {{
                font-weight: 700;
                font-size: 16px;
                color: {triage.get('color', '#065f46')};
                margin-bottom: 4px;
            }}
            .section {{
                margin-bottom: 24px;
            }}
            .section h2 {{
                font-size: 17px;
                color: #0f172a;
                border-bottom: 1px solid #cbd5e1;
                padding-bottom: 6px;
                margin-bottom: 12px;
            }}
            .grid {{
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 16px;
                margin-bottom: 16px;
            }}
            .data-item {{
                background: #f8fafc;
                padding: 10px 14px;
                border-radius: 8px;
                border: 1px solid #f1f5f9;
            }}
            .data-item label {{
                font-size: 11px;
                font-weight: 600;
                text-transform: uppercase;
                color: #64748b;
                display: block;
            }}
            .data-item span {{
                font-size: 15px;
                font-weight: 600;
                color: #0f172a;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin-top: 8px;
                font-size: 14px;
            }}
            th {{
                background-color: #f1f5f9;
                padding: 8px 12px;
                text-align: left;
                font-weight: 600;
                color: #475569;
            }}
            .disclaimer {{
                font-size: 12px;
                color: #94a3b8;
                border-top: 1px dashed #cbd5e1;
                padding-top: 14px;
                margin-top: 32px;
                line-height: 1.4;
            }}
            .btn-print {{
                display: inline-block;
                background-color: #10b981;
                color: white;
                padding: 8px 16px;
                border-radius: 6px;
                text-decoration: none;
                font-weight: 600;
                cursor: pointer;
                border: none;
                margin-bottom: 16px;
            }}
            @media print {{
                .btn-print {{ display: none; }}
                body {{ padding: 0; background: white; }}
                .container {{ box-shadow: none; border: none; }}
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <button class="btn-print" onclick="window.print()">🖨️ Print / Save as PDF</button>
            <div class="header">
                <div>
                    <h1>🌾 AgriFusion Sentinel</h1>
                    <div style="font-size: 14px; color: #047857; font-weight: 600;">Diagnostic Agronomy Assessment Report</div>
                </div>
                <div class="meta">
                    <div><strong>Specimen ID:</strong> {sample_name}</div>
                    <div><strong>Generated:</strong> {timestamp}</div>
                    <div><strong>Model:</strong> MobileNetV3-Large (E1)</div>
                </div>
            </div>

            <div class="triage-card">
                <div class="triage-badge">{triage.get('badge', 'Diagnosis Complete')}</div>
                <div style="font-size: 14px; color: #334155;">{triage.get('recommendation', '')}</div>
            </div>

            <div class="section">
                <h2>Clinical Pathology Profile</h2>
                <div class="grid">
                    <div class="data-item"><label>Primary Diagnosis</label><span>{agronomy.get('condition', 'Unknown')}</span></div>
                    <div class="data-item"><label>Host Crop</label><span>{agronomy.get('crop', 'Unknown')}</span></div>
                    <div class="data-item"><label>Pathogen Agent</label><span>{agronomy.get('pathogen_type', 'N/A')}</span></div>
                    <div class="data-item"><label>Risk Severity</label><span>{agronomy.get('severity', 'Moderate')}</span></div>
                </div>
                <div class="data-item" style="margin-top: 8px;">
                    <label>Observed Characteristic Symptoms</label>
                    <span style="font-size: 13px; font-weight: 400; color: #334155;">{agronomy.get('symptoms', 'None noted.')}</span>
                </div>
            </div>

            <div class="section">
                <h2>Confidence & Uncertainty Telemetry</h2>
                <div class="grid">
                    <div class="data-item"><label>Calibrated Probability</label><span style="color: #059669;">{confidence_pct}</span></div>
                    <div class="data-item"><label>Predictive Entropy</label><span>{diagnosis.get('entropy', 0.0):.3f} nats</span></div>
                    <div class="data-item"><label>Temperature Scaling (T)</label><span>{temp:.3f}</span></div>
                    <div class="data-item"><label>Out-of-Distribution Guard</label><span>{'Passed' if triage.get('is_reliable') else 'FLAGGED ALERT'}</span></div>
                </div>

                <div style="margin-top: 12px;">
                    <strong>Differential Top-5 Diagnosis Distribution</strong>
                    <table>
                        <thead><tr><th>Rank</th><th>Candidate Condition</th><th style="text-align: right;">Calibrated Confidence</th></tr></thead>
                        <tbody>{topk_rows}</tbody>
                    </table>
                </div>
            </div>

            <div class="section">
                <h2>Agronomic Treatment & Field Management Plan</h2>
                <div style="margin-bottom: 12px;">
                    <strong style="color: #b45309;">1. Immediate Cultural & Sanitary Interventions:</strong>
                    <div style="font-size: 13px; color: #334155; margin-top: 4px;">{agronomy.get('cultural_actions', 'N/A')}</div>
                </div>
                <div style="margin-bottom: 12px;">
                    <strong style="color: #047857;">2. Biological & Organic Solutions:</strong>
                    <div style="font-size: 13px; color: #334155; margin-top: 4px;">{agronomy.get('organic_remedies', 'N/A')}</div>
                </div>
                <div style="margin-bottom: 12px;">
                    <strong style="color: #1e3a8a;">3. Targeted Chemical Therapeutics:</strong>
                    <div style="font-size: 13px; color: #334155; margin-top: 4px;">{agronomy.get('chemical_treatments', 'N/A')}</div>
                </div>
                <div>
                    <strong style="color: #475569;">4. Preventive Season Management:</strong>
                    <div style="font-size: 13px; color: #334155; margin-top: 4px;">{agronomy.get('prevention', 'N/A')}</div>
                </div>
            </div>

            <div class="disclaimer">
                <strong>Standard Scientific Disclaimer:</strong> AgriFusion Sentinel is an edge-optimized AI research decision-support prototype. Predictions and Grad-CAM attention visualizations provide computational guidance and do not constitute an officially certified diagnostic guarantee. Field agronomic confirmation or laboratory assay is advised before executing large-scale chemical applications.
            </div>
        </div>
    </body>
    </html>
    """
    return html


def export_batch_csv(results: List[Dict[str, Any]]) -> str:
    """Format batch results as CSV."""
    df = pd.DataFrame(results)
    return df.to_csv(index=False)
