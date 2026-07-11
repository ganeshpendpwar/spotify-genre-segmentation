import pytest
import pandas as pd
import numpy as np
import os
import sys

# Ensure test context can find the src directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.preprocess import execute_preprocessing_pipeline

def test_data_segregation_and_dimensions():
    """Verifies metadata is completely isolated from numerical features."""
    # Create mock DataFrame mimicking Spotify data layout
    mock_data = pd.DataFrame({
        'track_id': ['track_1', 'track_2', 'track_1'],  # Contains a duplicate track
        'track_name': ['Song A', 'Song B', 'Song A'],
        'track_artist': ['Artist X', 'Artist Y', 'Artist X'],
        'playlist_name': ['Pop Hits', 'Rock Anthems', 'Pop Hits'],
        'playlist_genre': ['pop', 'rock', 'pop'],
        'danceability': [0.8, 0.5, 0.8],
        'energy': [0.9, 0.4, 0.9],
        'key': [1, 7, 1],
        'loudness': [-4.5, -8.2, -4.5],
        'mode': [1, 0, 1],
        'speechiness': [0.05, 0.08, 0.05],
        'acousticness': [0.1, 0.3, 0.1],
        'instrumentalness': [0.0, 0.01, 0.0],
        'liveness': [0.15, 0.2, 0.15],
        'valence': [0.75, 0.35, 0.75],
        'tempo': [120.0, 95.0, 120.0]
    })
    
    mock_csv_path = "data/raw/mock_spotify_songs.csv"
    os.makedirs(os.path.dirname(mock_csv_path), exist_ok=True)
    mock_data.to_csv(mock_csv_path, index=False)
    
    try:
        # Run preprocessor pipeline
        df_clean, metadata_df, features_scaled_df, _ = execute_preprocessing_pipeline(mock_csv_path)
        
        # System Assertions
        assert df_clean.shape[0] == 2, "Deduplication failed to safely drop duplicate records."
        assert 'playlist_genre' not in features_scaled_df.columns, "Target labels leaked into features matrix."
        assert 'track_name' not in features_scaled_df.columns, "String descriptions leaked into features matrix."
        assert features_scaled_df.shape[1] == 11, "Incorrect structural count of scaled audio features."
    finally:
        # Cleanup mock file
        if os.path.exists(mock_csv_path):
            os.remove(mock_csv_path)