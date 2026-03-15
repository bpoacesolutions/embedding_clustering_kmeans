from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "dog",
    "cat",
    "wolf",
    "lion",
    "pizza",
    "burger",
    "pasta",
    "spaghetti",
    "France",
    "Germany",
    "Italy",
    "Spain"
]

# Generate embeddings
embeddings = model.encode(sentences)

# Create clustering model
kmeans = KMeans(n_clusters=3, random_state=42)

# Assign cluster labels
labels = kmeans.fit_predict(embeddings)

# Display results
for sentence, label in zip(sentences, labels):
    print(f"{sentence} → cluster {label}")