import math
import numpy as np
import pandas as pd
from sklearn.cluster import AgglomerativeClustering, DBSCAN, KMeans


# --- KMeans (feature matrix rows = samples) ---
X = np.random.randn(50, 4)
kmeans_labels = KMeans(n_clusters=3, random_state=0, n_init="auto").fit_predict(X)


# --- DBSCAN (precomputed pairwise distances) ---
n = 10
rng = np.random.default_rng(0)
dist_matrix = np.abs(rng.standard_normal((n, n)))
dist_matrix = (dist_matrix + dist_matrix.T) / 2.0
np.fill_diagonal(dist_matrix, 0.0)
eps = float(np.median(dist_matrix[dist_matrix > 0])) if np.any(dist_matrix > 0) else 1.0
dbscan_precomputed = DBSCAN(eps=eps, min_samples=2, metric="precomputed").fit_predict(dist_matrix)


# --- DBSCAN on feature rows ---
df = pd.DataFrame(rng.standard_normal((20, 5)))
feat = df.astype(float).values
eps_from_dim = 1.0 / math.sqrt(feat.shape[1]) if feat.shape[1] else 1.0
dbscan_euclidean = DBSCAN(eps=eps_from_dim, min_samples=2, metric="euclidean").fit_predict(feat)


# --- Agglomerative (cosine on raw features) ---
agg_labels = AgglomerativeClustering(n_clusters=3, metric="cosine", linkage="average").fit_predict(X)
