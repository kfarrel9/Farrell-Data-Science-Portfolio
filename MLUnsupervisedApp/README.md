# Unsupervised Machine Learning Streamlit App

## TLDR (Too Long; Didn't Read)

Finding patterns, one dataset at a time! This interactive Streamlit app allows users to upload a dataset, explore three unsupervised machine learning methods, adjust hyperparameters, and visualize patterns within their data.

<p align="center">
  <img src="iris.png" width="300" alt="Iris Flower">
</p>

## Project Overview

This project is an interactive Streamlit app that allows users to upload their own CSV file (or use a preloaded dataset) to explore three unsupervised machine learning methods: K-means clustering, hierarchical clustering, and principal component analysis (PCA).

Unlike my previous machine learning app, this app does not require a target variable. Instead, users can explore patterns within their data, group similar observations, and reduce the number of dimensions while retaining as much variance as possible. Users can select numerical features, adjust hyperparameters, and interpret their results through visualizations and "Try it yourself!" questions. This project builds on various techniques learned in Introduction to Data Science, such as data preprocessing, standardization, clustering, dimensionality reduction, and hyper parameter selection.

### How to Use the App

1. Upload your own CSV dataset in the left panel of the app (If no dataset is uploaded, the provided Iris dataset will be used)
2. Select at least two numerical features to include in the models.
3. Select which of the three unsupervised machine learning methods you want to explore.
4. Adjust the number of clusters or principal components using the sliders when multiple values are available.
5. View the results and experiment with different hyperparameters and selected features.

## Project Access

[View the Live Streamlit App](https://farrell-unsupervised-ml.streamlit.app/)

## Project Features

- Upload custom CSV datasets or use the preloaded Iris dataset
- Preview the dataset and select numerical features
- Automatically clean and standardize data
- Perform K-means clustering, hierarchical clustering, and PCA
- Adjust model hyperparameters using interactive sliders
- Visualize clusters using two-dimensional PCA scatterplots
- Use the elbow method, dendrogram, and silhouette scores to help choose the number of clusters
- Explore explained variance and PCA loadings
- Interpret results through explanations and interactive questions

## Data and Data Preperation

### Original Dataset

This app includes the Iris dataset from OpenML as a preloaded dataset; however, users can also upload their own CSV files. The Iris dataset contains 150 observations from three species of iris flowers: Iris setosa, Iris versicolor, and Iris virginica.

Each flower has four numerical measurements:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

I chose this dataset because I thought it would be interesting to see whether the flowers could be grouped based on their measurements without telling the models which species each flower belongs to.

### Data Preparation

Before fitting the models, the dataset is processed:

- Columns that are completely empty and columns named "id" are removed
- Numerical columns are identified using select_dtypes()
- Users select which numerical features to include
- Rows containing missing values in the selected features are removed
- The dataset is checked to contain at least two selected numerical features and four complete observations
- Uses StandardScaler() to standardize the selected features

Standardization prevents features with larger measurement scales from having a greater influence on the models simply because of their scale.

## Methodology

### Machine Learning Models

Three unsupervised machine learning methods from scikit-learn are used in this app. The data is not split into training and testing sets because the goal of this app is to explore patterns rather than predict a target variable.

#### K-means Clustering

K-means clustering groups similar observations into k clusters. Observations are assigned to their nearest cluster centroid, and the centroids are updated until the algorithm converges or reaches its iteration limit. The KMeans() function is used with random_state=42 to make the results reproducible.

#### Hierarchical Clustering

Hierarchical clustering starts with each observation as its own cluster and progressively merges similar clusters. The AgglomerativeClustering() function is used with Ward linkage, which minimizes the increase in the within-cluster sum of squares at each merge.

#### Principal Component Analysis (PCA)

PCA reduces the number of dimensions in a dataset by creating new variables called principal components, which are linear combinations of the original features. The first principal component explains the greatest amount of variance, while each additional component explains as much of the remaining variance as possible while being uncorrelated with the previous components.

#### Hyperparameters

The hyperparameters that the user can adjust are:

- Number of Clusters (n_clusters) for K-means: Controls the number of clusters that the observations are divided into.
- Number of Clusters (n_clusters) for Hierarchical Clustering: Controls the number of clusters produced by the model.
- Number of Principal Components (n_components): Controls the number of principal components retained by PCA.

For both clustering methods, users can select between 2 and 10 clusters, depending on the number of observations in the dataset. For PCA, users can select between 2 and the maximum number of possible components, which depends on the number of selected features and observations. Each time a hyperparameter is changed, the model is refitted and the results are updated.

## Results and Visualization

### Model Evaluation

Since the models do not use a target variable, the app uses visualizations and diagnostics rather than classification metrics such as accuracy and precision to interpret the results.

### K-means Clustering

- Cluster Assignments: Displays the cluster assigned to each of the first five observations.
- Cluster Scatterplot: Uses PCA to visualize cluster assignments in two dimensions.
- Elbow Plot: Shows how the within-cluster sum of squares (WCSS) changes as k increases.

**Interpretations**

The elbow plot helps us determine a reasonable number of clusters. The goal is to find the point where the curve bends and begins to flatten out. After this point, adding more clusters provides smaller improvements in how closely the observations are grouped together.

<p align="center">
  <img src="images/kmeans.png" width="600" alt="K-means Cluster Scatterplot">
</p>

### Hierarchical Clustering

- Dendrogram: Shows how observations are progressively merged into larger clusters.
- Cluster Assignments: Displays the cluster assigned to each of the first five observations.
- Cluster Sizes: Displays the number of observations in each cluster.
- Cluster Scatterplot: Uses PCA to visualize the clusters in two dimensions.
- Silhouette Analysis: Displays the average silhouette score for different values of k and identifies which value produces the highest score.

**Interpretations**

Clusters that merge at lower heights on the dendrogram are more similar according to the linkage method. Large vertical gaps between merges suggest possible locations to cut the dendrogram when choosing the number of clusters. Silhouette scores range from -1 to 1. A score closer to 1 indicates well-separated clusters, a score near 0 suggests observations are near cluster boundaries, and a negative score suggests observations may fit better in another cluster.

<p align="center">
  <img src="images/hierarchical.png" width="750" alt="Hierarchical Clustering Dendrogram">
</p>

### Principal Component Analysis (PCA)

- Explained Variance: Shows the proportion of variance explained by each selected component.
- Cumulative Explained Variance: Shows the total proportion of variance retained as more components are included.
- PCA Scatterplot: Visualizes observations using the first two principal components.
- PCA Loadings Table: Displays the loadings of each original feature for each selected component.
- PCA Loadings Chart: Compares the loadings of PC1 and PC2.
- Explained Variance Bar Plot: Shows how much variance each possible component explains individually.

**Interpretations**

One approach to choosing the number of principal components is to select the fewest number that together explain at least 90% of the original variance. The loadings help us understand which original features contribute the most to each principal component. Larger absolute loading values indicate a greater contribution, while positive and negative values indicate the direction of the contribution.

<p align="center">
  <img src="images/pca.png" width="600" alt="PCA Explained Variance Bar Plot">
</p>

### Key Findings and Limitations

I found it interesting that the same dataset could be explored in multiple ways depending on the selected features and machine learning method. Increasing the number of clusters does not necessarily create more meaningful groups, and different diagnostics may suggest different values of k. Similarly, retaining more principal components explains more variance but reduces the benefits of dimensionality reduction. The app is limited to numerical features, and its results depend on the quality of the dataset and the features selected. Additionally, the two-dimensional scatterplots may not capture all relationships within the original dataset.

## How to Run Locally

How to run the app on your own computer:

1. Download or clone this GitHub repository
```bash
git clone https://github.com/kfarrel9/Farrell-Data-Science-Portfolio.git
```
2. Open the repository in VS Code
```bash
cd Farrell-Data-Science-Portfolio
```
3. Install the required libraries
```bash
pip install -r MLUnsupervisedApp/requirements.txt
```
4. Run the Streamlit app:
```bash
streamlit run MLUnsupervisedApp/unsupervisedapp_code.py
```

## Libraries and Skills

| Library | Version |
|---|---|
| Streamlit | 1.62.0 |
| pandas | 2.3.3 |
| NumPy | 2.5.2 |
| Matplotlib | 3.11.1 |
| scikit-learn | 1.9.1 |
| SciPy | 1.18.1 |

## References

- [Scikit-learn Clustering Documentation](https://scikit-learn.org/stable/modules/clustering.html)
- [Scikit-learn PCA Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Iris Dataset OpenML](https://www.openml.org/search?type=data&status=active&id=61)
