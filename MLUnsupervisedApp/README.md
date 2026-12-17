# Unsupervised Machine Learning Streamlit App

## TLDR (Too Long; Didn't Read)

Finding patterns, one dataset at a time! This interactive Streamlit app allows users to upload a dataset, explore three different unsupervised machine learning methods, adjust hyperparameters, and visualize patterns and relationships within their data.

<p align="center">
  <img src="iris.png" width="300" alt="Iris Flower">
</p>

## Project Overview

This project is an interactive Streamlit app that allows users to upload their own CSV file (or use a preloaded dataset) to explore three unsupervised machine learning methods: K-means clustering, hierarchical clustering, and principal component analysis (PCA). Unlike my previous machine learning app, which used a Decision Tree Classifier to predict a target variable, this app does not require a target variable. Instead, the goal of this app is to find patterns within a dataset, group similar observations together, and explore how we can reduce the number of dimensions in a dataset while retaining as much of the original variance as possible. Users can select which numerical features they want to include in the models and adjust the hyperparameters for each method. The app provides various visualizations and explanations to help users understand their results. I also included "Try it yourself!" questions throughout the app to encourage users to experiment with the different methods. This project builds on various unsupervised machine learning techniques learned in Introduction to Data Science, such as data preprocessing, standardization, clustering, dimensionality reduction, and hyperparameter selection.

### How to Use the App

1. Upload your own CSV dataset in the left panel of the app (If no dataset is uploaded, the provided Iris dataset will be used)
2. Select which numerical features you want to include in the models. At least two numerical features must be selected.
3. Select which of the three unsupervised machine learning methods you want to explore.
4. Adjust the number of clusters or principal components using the sliders when multiple values are available.
5. View the results, visualizations, and explanations for each method.
6. Adjust the hyperparameters and selected features to see how the results change.

## Project Access

[View the Live Streamlit App](https://farrell-unsupervised-ml.streamlit.app/)

## Project Features

- Upload custom CSV datasets or use the preloaded Iris dataset
- Preview the dataset and view the number of observations and variables
- Select numerical features to include in the models
- Automatically clean and standardize data
- Perform K-means clustering, hierarchical clustering, and PCA
- Adjust model hyperparameters using interactive sliders
- Visualize clusters using two-dimensional scatterplots
- Use the elbow method, dendrogram, and silhouette scores to help determine the number of clusters
- Explore explained variance and principal component loadings
- Explore how changing hyperparameters and selected features affects the results
- Learn how to interpret the results through explanations and interactive questions

## Data and Data Preperation

### Original Dataset

This app includes the Iris dataset from OpenML as a preloaded dataset; however, users can also upload their own CSV files. The Iris dataset contains 150 observations from three different species of iris flowers: Iris setosa, Iris versicolor, and Iris virginica.

Each flower has four numerical measurements:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

I chose this dataset because I thought it would be interesting to see whether the flowers could be grouped based on their measurements without telling the models which species each flower belongs to.

### Data Preparation

Before fitting the models, the dataset is processed:

- Columns that are completely empty are removed
- Columns named "id" are removed
- Numerical columns are identified using select_dtypes()
- Users select which numerical features they want to include
- Rows containing missing values in the selected features are removed
- The dataset is checked to make sure there are at least two selected numerical features and three complete observations
- Uses StandardScaler() to standardize the selected features

Standardizing the data is important because features may be measured on different scales. Standardization prevents features with larger measurement scales from having a greater influence on the models simply because of their scale.

## Methodology

### Machine Learning Models

Three unsupervised machine learning methods from scikit-learn are used in this app. Since the goal of this project is to explore patterns within the data rather than predict a target variable, the data is not split into training and testing sets.

#### K-means Clustering

K-means clustering is used to group similar observations into k clusters. Each observation is assigned to the nearest cluster centroid, and the centroids are updated based on the observations assigned to each cluster. This process is repeated until the algorithm converges or reaches its iteration limit. The KMeans() function is used with random_state=42 to make the results reproducible.

#### Hierarchical Clustering

Hierarchical clustering starts with each observation as its own cluster. Similar clusters are then progressively merged together. This app uses the AgglomerativeClustering() function with Ward linkage. Ward linkage merges clusters in a way that minimizes the increase in the within-cluster sum of squares.

#### Principal Component Analysis (PCA)

PCA is used to reduce the number of dimensions in a dataset while retaining as much of the original variance as possible. PCA creates new variables called principal components, which are linear combinations of the original features. The first principal component explains the greatest amount of variance, while each additional component explains as much of the remaining variance as possible while being uncorrelated with the previous components. The PCA() function is used to determine how much variance can be retained using fewer dimensions.

#### Hyperparameters

The hyperparameters that the user can adjust are:

- Number of Clusters (n_clusters) for K-means: This parameter controls the number of clusters that the observations are divided into.
- Number of Clusters (n_clusters) for Hierarchical Clustering: This parameter controls the number of clusters produced by the model.
- Number of Principal Components (n_components): This parameter controls the number of principal components retained by PCA. Keeping more components retains more variance, but reduces the benefits of dimensionality reduction.

For both clustering methods, users can select between 2 and 10 clusters, depending on the number of observations in the dataset. For PCA, users can select between 2 and the maximum number of possible principal components, which depends on the number of selected features and observations. Each time one of these parameters is changed, the model is refitted and the results are updated.

## Results and Visualization

### Model Evaluation

Unlike supervised machine learning, the methods used in this app do not have a target variable to compare their results to. Instead of using performance metrics such as accuracy and precision, the app provides various visualizations and diagnostics to help users interpret the results.

### K-means Clustering

- Cluster Assignments: Displays which cluster each of the first five observations was assigned to.
- Cluster Scatterplot: Uses PCA to visualize the clusters in two dimensions. Each point represents an observation, and points of the same color belong to the same cluster.
- Elbow Plot: Shows how the within-cluster sum of squares (WCSS) changes as the number of clusters increases.

**Interpretations**

The elbow plot helps us determine a reasonable number of clusters. The goal is to find the point where the curve bends and begins to flatten out. This point is known as the elbow. After this point, adding more clusters provides smaller improvements in how closely the observations are grouped together.

### Hierarchical Clustering

- Dendrogram: Shows how individual observations are progressively merged into larger clusters.
- Cluster Assignments: Displays which cluster each of the first five observations was assigned to.
- Cluster Sizes: Displays the number of observations assigned to each cluster.
- Cluster Scatterplot: Uses PCA to visualize the clusters in two dimensions.
- Silhouette Analysis: Displays the average silhouette score for different values of k.

**Interpretations**

The dendrogram allows us to visualize how clusters are formed. Clusters that merge at lower heights are more similar according to the linkage method. Large vertical gaps between merges suggest possible locations to cut the dendrogram when choosing the number of clusters. Silhouette scores range from -1 to 1. A score closer to 1 indicates that observations fit well within their assigned clusters and are separated from other clusters. A score near 0 suggests that observations are near the boundary between clusters, while a negative score suggests that observations may fit better in another cluster. The app also displays which value of k produces the highest average silhouette score.

### Principal Component Analysis (PCA)

- Explained Variance: Shows the proportion of the original variance explained by each selected principal component.
- Cumulative Explained Variance: Shows the total proportion of variance explained as more principal components are included.
- PCA Scatterplot: Visualizes the observations using the first two principal components.
- PCA Loadings Table: Displays the loading of each original feature for each selected principal component.
- PCA Loadings Chart: Compares the loadings of the first two principal components.
- Explained Variance Bar Plot: Shows how much variance each possible principal component explains individually.

**Interpretations**

The goal of PCA is to retain as much of the original variance as possible while using fewer dimensions. One approach is to select the fewest number of principal components that together explain at least 90% of the original variance. The loadings also help us understand which original features contribute the most to each principal component. Features with larger absolute loading values have a greater influence on that component, while positive and negative loading values indicate the direction of their contributions.

### Key Findings and Limitations

This project demonstrates how unsupervised machine learning can be used to explore a dataset without requiring a target variable. I found it interesting that the same dataset could be explored in multiple ways depending on which method was used and which features were selected. However, increasing the number of clusters does not necessarily mean that the clusters become more meaningful. The elbow plot, dendrogram, and silhouette scores can help users choose a reasonable number of clusters, but these methods may not always suggest the same value of k. Similarly, increasing the number of principal components retains more variance, but the goal of PCA is to reduce the number of dimensions in the dataset. Additionally, this app is limited to numerical features, and the results depend on the quality of the dataset and the features selected by the user. Since the scatterplots only display two principal components, they may not capture all of the relationships within the original dataset.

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
- [Iris Dataset Open ML](https://www.openml.org/search?type=data&status=active&id=61)
