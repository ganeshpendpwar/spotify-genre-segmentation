import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style="whitegrid")

def plot_correlation_matrix(features_df: pd.DataFrame):
    """Generates the mandatory core feature correlation matrix heatmap."""
    plt.figure(figsize=(10, 8))
    corr = features_df.corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
    plt.title("Mandatory Feature Correlation Matrix (Audio Features Fields)", fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.show()

def plot_feature_distributions(features_df: pd.DataFrame):
    """Generates multi-feature distribution subplots to inspect distribution warp/skewness."""
    cols = features_df.columns
    fig, axes = plt.subplots(3, 4, figsize=(18, 11))
    axes = axes.flatten()
    
    for i, col in enumerate(cols):
        sns.histplot(features_df[col], kde=True, ax=axes[i], color='teal')
        axes[i].set_title(f'Distribution: {col}', fontsize=10)
        
    # Remove unused subplots dynamically
    if len(cols) < len(axes):
        for j in range(len(cols), len(axes)):
            fig.delaxes(axes[j])
            
    plt.tight_layout()
    plt.show()

def plot_pca_clusters(metadata_df: pd.DataFrame, hue_column: str, title: str):
    """Plots clusters against real playlist parameters dynamically over a 2D PCA space."""
    plt.figure(figsize=(10, 7))
    sns.scatterplot(
        data=metadata_df, x='PCA1', y='PCA2', 
        hue=hue_column, palette='tab10' if hue_column == 'cluster' else 'Set2', 
        alpha=0.6, edgecolor=None
    )
    plt.title(title, fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.show()