# app/services/model_service.py
import ollama
from app.database.models import init_db, save_model

def discover_models():
    models = ollama.list()
    for model in models.get('models', []):
        # Use the correct key from Ollama's API response
        save_model(
            name=model['name'],
            modified=model.get('modified_at', 'Unknown'),  # Use 'modified_at' or check docs
            size=model['size']
        )
    return models['models']
