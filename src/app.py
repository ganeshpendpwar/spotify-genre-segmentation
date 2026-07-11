from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.preprocess import execute_preprocessing_pipeline, load_config
from src.models import fit_kmeans_model, run_recommendation_engine

app = FastAPI(title="Spotify Genre Segmentation API", version="1.0")

# Global state variables initialized on startup
config = load_config("config.yaml")
raw_data_path = config.get("raw_data_path", "data/raw/spotify_songs.csv")
n_cl = config.get("n_clusters", 5)

print("Initializing Recommendation Server and Loading Data Assets...")
_, metadata, features_scaled, _ = execute_preprocessing_pipeline(raw_data_path)
_, metadata_clustered = fit_kmeans_model(features_scaled, metadata, n_clusters=n_cl)
print("Application Assets Successfully Backed into System Memory.")

class RecommendationRequest(BaseModel):
    track_name: str
    top_n: int = 5

@app.get("/")
def read_root():
    return {"status": "online", "engine": "Spotify K-Means Unsupervised Segmenter"}

@app.post("/recommend")
def get_recommendations(request: RecommendationRequest):
    recs = run_recommendation_engine(metadata_clustered, track_name=request.track_name, top_n=request.top_n)
    if recs is None:
        raise HTTPException(status_code=404, detail=f"Track '{request.track_name}' not found in asset index.")
    return recs.to_dict(orient="records")