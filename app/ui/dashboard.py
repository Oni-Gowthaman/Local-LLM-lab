# app/ui/dashboard.py
import streamlit as st
from app.services.model_service import discover_models
from app.database.models import get_all_models
from app.benchmarks.benchmark_utils import run_benchmark

# def show_dashboard():
#     st.title("Local LLM Lab")
#     st.sidebar.header("Model Management")
    
#     if st.sidebar.button("Refresh Models"):
#         models = discover_models()
#         st.success(f"Found {len(models)} models")
    
#     model_list = get_all_models()
#     st.dataframe(model_list)

# app/ui/dashboard.py
def show_dashboard():
    st.title("Local LLM Lab")
    st.sidebar.header("Model Management")
    
    if st.sidebar.button("Refresh Models"):
        models = discover_models()
        st.success(f"Found {len(models)} models")
    
    model_list = get_all_models()
    st.dataframe(model_list)
    
    st.sidebar.header("Benchmarking")
   # app/ui/dashboard.py
    model_name = st.sidebar.selectbox("Select Model", [m[1] for m in model_list])
    prompt = st.sidebar.text_area("Enter Prompt")
    
    if st.sidebar.button("Run Benchmark"):
        if prompt:
            response_time, tokens = run_benchmark(model_name, prompt)
            st.success(f"Response Time: {response_time:.2f}s | Tokens: {tokens}")

