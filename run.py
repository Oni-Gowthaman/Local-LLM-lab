import sys
import streamlit as st
from pathlib import Path
sys.path.append(str(Path(__file__).parent / 'app'))
from app.ui.dashboard import show_dashboard

if __name__ == "__main__":
    st.set_page_config(page_title="Local LLM Lab")
    show_dashboard()
