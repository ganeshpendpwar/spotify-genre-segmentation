import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

def analyze_elbow_method(features_scaled_df: pd.DataFrame, max_k: int = 10):
    """Mathematically plots Within-Cluster Sum of Squares to discover optimal clusters."""
    wcss = []
    k_range = range(2, max_k + 1)
    
    for k in k_range:
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(features_scaled_df)
        wcss.append(kmeans.inertia_)
        
    plt.figure(figsize=(8, 4))
    plt.plot(k_range, wcss, marker='o', linestyle='--', color='darkblue')
    plt.xlabel('Number of Clusters (k)')
    plt.ylabel('WCSS')
    plt.title('Elbow Method for Cluster Count Verification', fontsize=11, fontweight='bold')
    plt.show()

def fit_kmeans_model(features_scaled_df: pd.DataFrame, metadata_df: pd.DataFrame, n_clusters: int):
    """Trains K-Means algorithm securely strictly on isolated numerical data."""
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    cluster_labels = kmeans.fit_predict(features_scaled_df)
    
    # Append mathematical cluster assignments back securely
    metadata_df['cluster'] = cluster_labels
    
    # Reduce dimensions using 2D PCA exclusively for visualization tracking
    pca = PCA(n_components=2, random_state=42)
    pca_features = pca.fit_transform(features_scaled_df)
    metadata_df['PCA1'] = pca_features[:, 0]
    metadata_df['PCA2'] = pca_features[:, 1]
    
    return kmeans, metadata_df

def run_recommendation_engine(metadata_df: pd.DataFrame, track_name: str, top_n: int = 5):
    """Recommends similar auditory tracks sharing the target track's mathematical cluster."""
    matched = metadata_df[metadata_df['track_name'].str.lower() == track_name.lower()]
    
    if matched.empty:
        print(f" Track '{track_name}' was not located in the dataset index.")
        return None
        
    target_cluster = matched.iloc[0]['cluster']
    target_genre = matched.iloc[0]['playlist_genre']
    
    print(f"\n Found Target Track: '{track_name}' -> Classified in Cluster {target_cluster} (Original Genre: {target_genre})")
    
    # Draw uniform samples belonging entirely to that structural neighborhood
    recs = metadata_df[metadata_df['cluster'] == target_cluster].sample(n=top_n, random_state=42)
    return recs[['track_name', 'track_artist', 'playlist_genre']]