# app/benchmarks/benchmark_utils.py
import ollama
import time
from app.database.models import save_benchmark

def run_benchmark(model_name, prompt):
    start_time = time.time()
    response = ollama.generate(model=model_name, prompt=prompt)
    end_time = time.time()
    response_time = end_time - start_time
    tokens = len(response["response"].split())  # Simplified token count
    save_benchmark(model_name, prompt, response_time, tokens)
    return response_time, tokens
