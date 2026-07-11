import sys
import os
# Ensure execution context includes root directory pathing
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
from src.preprocess import execute_preprocessing_pipeline, load_config
from src.visualize import plot_correlation_matrix, plot_feature_distributions, plot_pca_clusters
from src.models import analyze_elbow_method, fit_kmeans_model, run_recommendation_engine

def main():
    config = load_config("config.yaml")
    raw_data_path = config.get("raw_data_path", "data/raw/spotify_songs.csv")
    
    if not os.path.exists(raw_data_path):
        print(f" [Error]: Missing data source path file at '{raw_data_path}'. Place your csv dataset inside data/raw/ directory.")
        return

    print("--- STEP 1: Running Preprocessing Operations ---")
    df_clean, metadata, features_scaled, scaler = execute_preprocessing_pipeline(raw_data_path)
    print(f"Dataset successfully cleaned. Records remaining: {df_clean.shape[0]}\n")
    
    print("--- STEP 2: Running Data Visualizations & EDA Heatmaps ---")
    plot_correlation_matrix(features_scaled)
    plot_feature_distributions(features_scaled)
    
    print("--- STEP 3: Hyperparameter Selection Tuning ---")
    analyze_elbow_method(features_scaled, max_k=8)
    
    # Extract structural hyperparameter configuration setting
    n_cl = config.get("n_clusters", 5)
    print(f"--- STEP 4: Training K-Means Engine Clustering (k={n_cl}) ---")
    model, metadata_clustered = fit_kmeans_model(features_scaled, metadata, n_clusters=n_cl)
    
    print("--- STEP 5: Mapping Clusters and Evaluating Parameter Alignments ---")
    plot_pca_clusters(metadata_clustered, 'cluster', "Mathematical Clusters Map via PCA Spatial Projection")
    plot_pca_clusters(metadata_clustered, 'playlist_genre', "Real-World Playlist Genre Parameters Overlaid")
    
    print("\n=== Cross-Tabulation Analysis Matrix Breakdown ===")
    crosstab = pd.crosstab(metadata_clustered['cluster'], metadata_clustered['playlist_genre'], normalize='index') * 100
    print(crosstab.round(2).to_string())
    print("====================================================\n")
    
    print("--- STEP 6: Testing Final Recommendation Engine System Output Foundations ---")
    test_song = config.get("test_track_name", "Blinding Lights")
    recommendations = run_recommendation_engine(metadata_clustered, track_name=test_song, top_n=5)
    
    if recommendations is not None:
        print(f"\nRecommended Matches for '{test_song}':")
        print(recommendations.to_string(index=False))

if __name__ == "__main__":
    main()