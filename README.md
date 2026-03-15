# Clustering Text Embeddings with K-Means

## Overview

This example demonstrates how to automatically group similar pieces of text using **clustering**.

Text is first converted into **vector embeddings**, which capture semantic meaning. These vectors can then be grouped using clustering algorithms that identify patterns in the data.

Clustering is a form of **unsupervised machine learning**, meaning the algorithm discovers structure in the data without labeled examples.

---

## From Text to Embeddings

Using a pretrained language model, each word or sentence can be converted into a numerical vector.

Example:

```text
"dog"
↓
[0.12, -0.48, 0.91, ...]
```

These vectors represent positions in a high-dimensional semantic space.

Words with similar meanings tend to appear **close together in this space**.

---

## What Is Clustering?

Clustering is the process of grouping similar data points together.

Given a set of vectors, the goal is to partition them into groups (called **clusters**) such that:

* points inside the same cluster are similar
* points in different clusters are less similar

Unlike classification, clustering does not require predefined labels.

---

## K-Means Clustering

This example uses the **K-Means algorithm**, one of the most widely used clustering techniques.

K-Means works by:

1. Choosing a fixed number of clusters (**K**)
2. Placing cluster centers (called **centroids**) in the data space
3. Assigning each data point to the nearest centroid
4. Updating centroid positions based on assigned points
5. Repeating until the clusters stabilize

The result is a partition of the data into K clusters.

---

## Example Dataset

This example uses three conceptual groups:

Animals

```text
dog
cat
wolf
lion
```

Food

```text
pizza
burger
pasta
spaghetti
```

Countries

```text
France
Germany
Italy
Spain
```

The clustering algorithm groups these words based on their **semantic similarity in embedding space**.

---

## Libraries Used

Sentence embeddings are generated using:

* sentence-transformers

Clustering is performed using:

* scikit-learn

Embedding model:

```text
all-MiniLM-L6-v2
```

This model produces **384-dimensional sentence embeddings**.

---

## Installation

Install dependencies:

```bash
pip install sentence-transformers scikit-learn
```

---

## Running the Example

Execute:

```bash
python main.py
```

The script prints each sentence along with the cluster it was assigned to.

Example output:

```text
dog → cluster 0
cat → cluster 0
wolf → cluster 0

pizza → cluster 1
burger → cluster 1
pasta → cluster 1

France → cluster 2
Germany → cluster 2
Italy → cluster 2
```

The algorithm identifies groups based on **semantic relationships encoded in the embeddings**.

---

## Applications

Clustering embeddings is commonly used for:

* topic discovery in large document collections
* recommendation systems
* customer segmentation
* organizing search results
* grouping similar queries

---

## References

* Hugging Face
* sentence-transformers
* scikit-learn
