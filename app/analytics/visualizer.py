# app/analytics/visualizer.py
import sqlite3
import pandas as pd
import plotly.express as px

def plot_benchmark_results():
    conn = sqlite3.connect("models.db")
    df = pd.read_sql("SELECT * FROM benchmarks", conn)
    conn.close()
    fig = px.bar(df, x='model_name', y='response_time', title='Average Response Time by Model')
    return fig
