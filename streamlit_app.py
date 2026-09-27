"""
AgriFusion Sentinel — Streamlit Cloud Entrypoint Alias.
Redirects execution to app.py for seamless Streamlit Community Cloud deployment.
"""

from app import main

if __name__ == "__main__":
    main()
