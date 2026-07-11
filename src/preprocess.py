import pandas as pd
from sklearn.preprocessing import StandardScaler
import yaml

def load_config(config_path="config.yaml"):
    """Loads global operational parameters."""
    with open(config_path, "r") as f:
        return yaml.safe_load(f)

def execute_preprocessing_pipeline(data_path: str):
    """
    Cleans data, drops duplicates, isolates metadata, and scales numerical audio features.
    """
    # Load configuration parameters
    config = load_config()
    feature_cols = config.get("feature_columns", [
        'danceability', 'energy', 'key', 'loudness', 'mode', 
        'speechiness', 'acousticness', 'instrumentalness', 
        'liveness', 'valence', 'tempo'
    ])
    
    # Load pristine source dataset
    df = pd.read_csv(data_path)
    
    # 1. Drop records missing critical metrics or target validation items
    df.dropna(subset=feature_cols + ['playlist_genre', 'playlist_name'], inplace=True)
    
    # 2. Prevent data leakage by dropping duplicate tracks
    df.drop_duplicates(subset=['track_id'], keep='first', inplace=True)
    
    # 3. Segregate Metadata from pure numerical parameters to isolate the clustering engine
    metadata_df = df[['track_id', 'track_name', 'track_artist', 'playlist_name', 'playlist_genre']].copy()
    features_raw = df[feature_cols].copy()
    
    # 4. Implement Feature Scaling Guardrails (StandardScaler)
    scaler = StandardScaler()
    features_scaled = scaler.fit_transform(features_raw)
    features_scaled_df = pd.DataFrame(features_scaled, columns=feature_cols)
    
    return df, metadata_df, features_scaled_df, scaler