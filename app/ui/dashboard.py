# app/ui/dashboard.py
import streamlit as st
from app.services.model_service import discover_models
from app.database.models import get_all_models

def show_dashboard():
    st.title("Local LLM Lab")
    st.sidebar.header("Model Management")
    
    if st.sidebar.button("Refresh Models"):
        models = discover_models()
        st.success(f"Found {len(models)} models")
    
    model_list = get_all_models()
    st.dataframe(model_list)
