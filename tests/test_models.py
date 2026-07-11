import pytest
import pandas as pd
from src.models import fit_kmeans_model

def test_kmeans_assignment():
    """Validates K-Means appends appropriate metadata clusters."""
    mock_features = pd.DataFrame({
        'danceability': [0.1, -0.2, 0.8, 0.9],
        'energy': [0.1, -0.1, 0.7, 0.85]
    })
    mock_metadata = pd.DataFrame({
        'track_name': ['Track 1', 'Track 2', 'Track 3', 'Track 4'],
        'playlist_genre': ['classical', 'classical', 'pop', 'pop']
    })
    
    _, updated_metadata = fit_kmeans_model(mock_features, mock_metadata, n_clusters=2)
    
    assert 'cluster' in updated_metadata.columns, "Cluster labels column was not appended."
    assert updated_metadata['cluster'].nunique() == 2, "Model failed to establish distinct clusters."