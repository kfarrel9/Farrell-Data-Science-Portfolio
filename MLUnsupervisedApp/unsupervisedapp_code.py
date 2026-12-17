import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

### INTRO APP

st.set_page_config(page_title = "Unsupervised ML Explorer", layout = "wide")

# Introduce the App and explain hwo the user can use the app
st.title("Unsupervised ML Explorer")

st.write( "This app allows you to upload your own CSV dataset or use the" \
         " provided Iris dataset to explore three unsupervised machine learning methods: "\
         " K-means clustering, hierarchical clustering, and principal component analysis (PCA)."\
         " You can select features, adjust model hyperparameters, and visualize results." \
         " To get started, use the left sidebar to select a dataset and choose your features.")




### UPLOAD DATA

# add a sidebar where the user can uplaod a CSV file
st.sidebar.header("1. Upload Data")
user_uploaded_file = st.sidebar.file_uploader("Upload your CSV file", type=["csv"])

# if the user uplaods a file, read that dataset
# if not, use the Iris dataset already included in project
if user_uploaded_file is not None:
    df = pd.read_csv(user_uploaded_file)
else:
    st.sidebar.info("No file uploaded. Using the Iris dataset.")
   
    df = pd.read_csv("MLUnsupervisedApp/iris.csv")
    st.sidebar.write("The Iris dataset contains measurements of three"
                         " different species of iris flowers. Can we identify"
                         " these groups without telling our models which"
                         " species each flower belongs to?")
    # Display a photo of an iris
    st.sidebar.image("MLUnsupervisedApp/iris.png",
                     caption="Iris Flower", width=220)



    
### CLEAN DATA

# Remove empty columns
df = df.dropna(axis=1, how="all")

# Remove ID column if present
# the id just identifies an observation and is not useful for clustering or PCA
if "id" in df.columns:
    df = df.drop(columns=["id"])

# Check for empty dataset
# if all data is removed, display an error
if df.empty:
    st.error("There is no data left after cleaning.")
    st.stop()






### DISPLAY DATA

# Display first five rows
# Separate sections of the app with a divider
st.divider()
st.subheader("Dataset Preview")
st.dataframe(df.head())

# Display the number of observations and variables in the dataset
st.write("Number of observations:", df.shape[0])
# gives num of rows
st.write("Number of variables:", df.shape[1])
# gives num of columns






### SELECT FEATURES

# Identify the numerical columns in the dataset
# K-means, hierarchical clustering, and PCA require numerical features
numeric_columns = df.select_dtypes(include=np.number).columns.tolist()

# Allow the user to select which features to include in the models
# All numerical columns are selected by default
st.sidebar.header("2. Select Features")

feature_names = st.sidebar.multiselect("Choose features", options=numeric_columns, default=numeric_columns)

# Check that at least two features are selected
# Two features are needed for our two dim visualizations
if len(feature_names) < 2:
    st.error("Please select at least two numerical features.")
    st.stop()

# Define X as the features selected by the user
# no target variable (unsupervised learning)
X = df[feature_names]

# Remove rows with missing values in the selected features
X = X.dropna()

# Check that enough observations remain to perform clustering
if len(X) < 3:
    st.error("At least three complete observations are required.")
    st.stop()




### STANDARDIZE FEATURES

from sklearn.preprocessing import StandardScaler

# Standardize the selected features so that each feature has a mean of 0 and a standard deviation of 1
# prevents features with larger scales from dominating the model

scaler = StandardScaler()
X_std = scaler.fit_transform(X)
# calculates mean and sds  and standardizes data


# Display an explanation of why the features are standardized
st.divider()
st.subheader("Feature Standardization")

st.write("The selected features have been standardized to have a mean of 0" \
         " and a standard deviation of 1." \
         " This prevents features with larger measurement scales" \
         " from having a greater influence on the models.")


### CREATE TABS FOR THE TRHEE DIF MODELS

# Seperate the three unsupervised learning methods into tabs
# allows user to easily switch between models while keeping them seperate

st.divider()

tab1,tab2, tab3 = st.tabs(["K-means Clustering", "Hierarchical Clustering", "Principal Component Analysis (PCA)"])





### K-MEANS CLUSTERING

from sklearn.cluster import KMeans

with tab1:
    st.header("K means Clustering")
    st.write("K-means clustering is a method that groups observations into k clusters" \
             " based on the distance between observations and cluster centroids.")

    # Limit the maximum number of clusters to 10 or one less than the number of observations, whichever is smaller
    max_k = min(10, len(X) - 1)

    st.info("Try it yourself! Start with 2 clusters and gradually increase k. How do the clusters change? Does adding more clusters always seem worthwhile?")

    # Allow the user to select the number of clusters
    # Default to 3 clusters if the dataset is large enough
    k = st.slider("Number of Clusters (k)", 2, max_k, min(3, max_k))

    # Initialize the K-means model
    # Random state makes the results reproducible
    kmeans = KMeans(n_clusters = k, random_state = 42)

    # Fit the model using the standardized features
    # Assign each observation to a cluster
    clusters = kmeans.fit_predict(X_std)




    ## DISPLAY CLUSTER ASSIGNMENTS

    # Create a copy of selected features
    # allows display of cluster assignments without changing X
    df_clusters = X.copy()

    # Add the cluster assigned to each observation as a new column
    df_clusters["Cluster"]= clusters

    # Display the first five observations and their assigned clusters
    st.divider()
    st.subheader("Cluster Assignments")
    st.dataframe(df_clusters.head())


    ### USE PCA TO VISUALIZE RESULTS

    from sklearn.decomposition import PCA

    # Reduce dimensions to 2
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_std)

    # plot clusters
    st.divider()
    st.subheader("Cluster Scatterplot")
    plt.figure(figsize=(8,7))

    # iterate over unique cluser label
    for cluster_label in np.unique(clusters):
        # get indices of obs belonging to current cluster
        indices = np.where(clusters == cluster_label)
    
        # plot observations belonging to each cluster
        plt.scatter(X_pca[indices, 0], X_pca[indices, 1], edgecolor='k', s=60, label = f'Cluster {cluster_label}')


    #label of graph
    plt.xlabel("Principal Component 1")
    plt.ylabel("Principal Component 2")
    plt.title("K-means Clustering: 2D PCA Projection")
    plt.legend(loc='best')
    plt.grid(True)
    st.pyplot(plt.gcf())
    plt.close()



    ### UNDERSTANDING THE RESULTS
    st.divider()
    st.subheader("Understanding the Results")

    # Explain the results based on the number of clusters selected by the user
    st.write("The K-means model was set to group the observations into", k,
             "clusters based on the", len(feature_names), "selected features." " Each point in the scatterplot represents an observation." \
             " Points with the same color belong to the same cluster." " PCA reduces the", len(feature_names), "selected features into" \
             " two principal components so that the clusters can be" \
             " visualized in two dimensions.")



    ### ELBOW PLOT
    st.divider()
    st.subheader("Elbow Method for Choosing k")

    # Define the range of k values to try
    ks = range(1, max_k + 1)
    # Create an empty list to store the within-cluster sum of squares for each k
    wcss = []

    # Fit a K-means model for each possible number of clusters
    for k_value in ks:
        km = KMeans(n_clusters=k_value, random_state=42)
        km.fit(X_std)
        # Inertia= sum of squared distances within clusters
        wcss.append(km.inertia_)

    # Plot the Elbow Method result
    plt.figure(figsize=(8, 6))
    plt.plot(ks, wcss, marker='o')


    # Label the axes and graph
    plt.xlabel("Number of Clusters (k)")
    plt.xticks(ks)
    plt.ylabel("Within-Cluster Sum of Squares (WCSS)")
    plt.title("Elbow Method for Optimal k")
    plt.grid(True)
    st.pyplot(plt.gcf())
    plt.close()


    st.divider()
    st.subheader("Understanding the Elbow Method")

    # Explain how to interpret the elbow plot
    st.write("The elbow plot shows how the within-cluster sum of squares" \
             " (WCSS) changes as the number of clusters increases. To choose an appropriate number of clusters, look for the" \
        " point where the curve bends and begins to flatten out." \
             " This point is known as the elbow." "The elbow suggests a reasonable value of k because adding" \
             " more clusters beyond this point provides smaller improvements" \
             " in how closely observations are grouped together." "You currently selected", k, "clusters." \
             " Try adjusting the slider to match the value of k at the elbow.")



    
### HIERARCHICAL CLUSTERING

from scipy.cluster.hierarchy import linkage, dendrogram
from sklearn.cluster import AgglomerativeClustering

with tab2:
    st.header("Hierarchical Clustering")

    st.write("Hierarchical clustering groups similar observations together" \
             " by starting with each observation as its own cluster and" \
             " progressively merging clusters based on their similarity.")

    # Use standardized features
    # X_scaled - notation used for hierarchical clustering
    X_scaled = X_std

    st.info("Try it yourself! Use the dendrogram to predict the best number of clusters before looking at the silhouette scores. Do the two methods agree?")

    # Allow user to select the number of clusters
    # Default to 4 clusters if the dataset is large enough
    k = st.slider("Number of Clusters (k)", 2, max_k, min(4, max_k),
                  key = "hierarchical_k")


    # Initialize the agglomerative clustering model using Ward linkage
    agg = AgglomerativeClustering(n_clusters = k, linkage="ward")
    # Fit the model and assign each observation to a cluster
    cluster_labels = agg.fit_predict(X_scaled)




    ### DENDROGRAM

    # Compute the linkage matrix using Ward linkage- records how clusters are merged
    Z = linkage(X_scaled, method="ward")


    # Display dendrogram
    st.divider()
    st.subheader("Hierarchical Clustering Dendrogram")
    plt.figure(figsize=(20, 7))
    dendrogram(Z)


    # Label the axes and graph
    plt.title("Hierarchical Clustering Dendrogram")
    plt.xlabel("Observations")
    plt.ylabel("Distance")
    plt.xticks(rotation = 90, fontsize = 7)
    st.pyplot(plt.gcf())
    plt.close()




    ### UNDERSTANDING THE DENDROGRAM

    st.divider()
    st.subheader("Understanding the Dendrogram")

    # Explain how to interpret the dendrogram
    st.write("The dendrogram shows how individual observations are" \
             " progressively merged into larger clusters." " The height at which two branches merge represents" \
             " the linkage distance between the clusters being merged." \
             " Clusters that merge at lower heights are more similar. A large vertical gap between merges suggests a possible" \
             " location to cut the dendrogram when choosing the number of clusters." "The number of clusters you currently selected is", k,
             ". Use the dendrogram to determine whether this is a reasonable choice.")


    ### DISPLAY CLUSTER ASSIGNMENTS

    # Create a copy of the selected features
    # Add the cluster assigned to each observation
    results = X.copy()
    results["Cluster"] = cluster_labels

    # Display the first five observations and their assigned clusters
    st.divider()
    st.subheader("Cluster Assignments")
    st.dataframe(results.head())



    ### DISPLAY CLUSTER SIZES
    # Count the number of observations assigned to each cluster
    st.subheader("Cluster Sizes")
    st.write(results["Cluster"].value_counts())
    # Explain the cluster sizes
    st.write("The table above shows how many observations were assigned to each of the", k, "clusters.")


    ### USE PCA TO VISUALIZE RESULTS

    from sklearn.decomposition import PCA

    # Reduce dimensions to 2
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_scaled)

    # Plot clusters
    st.divider()
    st.subheader("Cluster Scatterplot")
    plt.figure(figsize = (8,7))

    # Color observations based on their assigned cluster
    scatter = plt.scatter(X_pca[:, 0], X_pca[:, 1],
                          c = cluster_labels, cmap = 'viridis',
                          s = 60, edgecolor = 'k')

    # Label the graph
    plt.xlabel("Principal Component 1")
    plt.ylabel("Principal Component 2")
    plt.title("Hierarchical Clustering: 2D PCA Projection")
    plt.colorbar(scatter, label="Cluster")
    plt.grid(True)
    st.pyplot(plt.gcf())
    plt.close()


   
    ### UNDERSTANDING THE RESULTS

    st.divider()
    st.subheader("Understanding the Results")
    # Explain the clustering results
    st.write("Using Ward linkage, the model grouped the observations into", k,
             " clusters based on the", len(feature_names), "selected features." " Each point represents one observation. Points of the same color" \
             " belong to the same cluster, as shown by the colorbar. PCA allows us to visualize the clusters on a two-dimensional graph" \
             " even when more than two features are selected.")




    ### SILHOUETTE ANALYSIS

    from sklearn.metrics import silhouette_score

    st.divider()
    st.subheader("Silhouette Analysis for Choosing k")

    # Define the range of k values to try
    k_range = range(2, max_k + 1)
    # Create an empty list to store silhouette scores
    sil_scores = []


    # Fit a hierarchical clustering model for each k
    for k_value in k_range:
        labels = AgglomerativeClustering(n_clusters = k_value,
                                         linkage = "ward").fit_predict(X_scaled)

        # Calculate and store the silhouette score for each k
        score = silhouette_score(X_scaled, labels)
        sil_scores.append(score)

    # Plot silhouette scores
    plt.figure(figsize=(8,7))

    plt.plot(list(k_range), sil_scores, marker = "o")

    # Label the axes and graph
    plt.xticks(list(k_range))
    plt.xlabel("Number of Clusters (k)")
    plt.ylabel("Average Silhouette Score")
    plt.title("Silhouette Analysis for Hierarchical Clustering")
    plt.grid(True)
    st.pyplot(plt.gcf())
    plt.close()

    # Find the k value with the highest silhouette score
    best_k = list(k_range)[np.argmax(sil_scores)]
    st.write("Best k based on silhouette score:", best_k)
    st.write("Highest silhouette score:", round(max(sil_scores), 3))




    ### UNDERSTANDING SILHOUETTE SCORES

    st.divider()
    st.subheader("Understanding Silhouette Scores")

    # Explain how to interpret silhouette scores
    st.write("Silhouette scores range from -1 to 1. A score closer to 1 means observations fit well within their assigned clusters and are separated from other clusters." 
             "A score near 0 means clusters may overlap, while a negative score suggests that " "" \
             "observations may be assigned to the wrong cluster. Based on the silhouette scores, the suggested number of clusters is",
             best_k, "while the number you currently selected is", k, ".")






    ### PRINCIPAL COMPONENT ANALYSIS

    from sklearn.decomposition import PCA

    with tab3:
        st.header("Principal Component Analysis (PCA)")
        st.write("PCA is a method used to reduce the number of dimensions in a dataset" \
             " while retaining as much of the original variance as possible.")


        st.info("Try it yourself! Change the number of principal components"
            " and observe how the cumulative explained variance changes."
            " What is the fewest number of components you can keep while"
            " still retaining at least 90" "%" "of the original variance?")


         # Limit the number of components based on the selected features and number of observations
        max_components = min(X.shape[0], X.shape[1])

        # If only two components are possible, no slider is needed
        if max_components == 2:
                n_components = 2
                st.info("Only two principal components are available.")
        else:
                n_components = st.slider("Number of Principal Components",
                                 2, max_components, 2)


        # Initialize the PCA model
        pca = PCA(n_components = n_components)
        # Fit PCA using the standardized features
        X_pca = pca.fit_transform(X_std)
        # Calculate the proportion of variance explained by each component
        explained_variance = pca.explained_variance_ratio_




        ### EXPLAINED VARIANCE

        st.divider()
        st.subheader("Explained Variance")
        # Display the proportion of vari explained by each component
        st.write("Explained Variance Ratio:", explained_variance)
        # Calculate the cumu proportion of vari explained
        cumulative_variance = np.cumsum(explained_variance)


        st.write("Cumulative Explained Variance:", cumulative_variance)
        # Explain how much of the original variance is retained
        st.write("The", n_components, "selected principal components capture",
                round(cumulative_variance[-1] * 100, 2),
                "%" " of the variance in the original standardized features.")



        ### PCA SCATTERPLOT

        # Plot the first two principal components
        st.divider()
        st.subheader("PCA Scatterplot")
        plt.figure(figsize=(8,7))
        plt.scatter(X_pca[:, 0], X_pca[:, 1],
                edgecolor='k')

        # Label the axes and graph
        plt.xlabel("Principal Component 1")
        plt.ylabel("Principal Component 2")
        plt.title("PCA: First Two Principal Components")
        plt.grid(True)
        st.pyplot(plt.gcf())
        plt.close()


   
        ### UNDERSTANDING THE RESULTS

        st.divider()
        st.subheader("Understanding the Results")

        # Explain the PCA scatterplot
        st.write("Each point represents one observation in the dataset." \
                " The graph shows the first two principal components." 
                " The first principal component captures",
                round(explained_variance[0] * 100, 2),
                "%" " of the original variance, while the second captures",
                round(explained_variance[1] * 100, 2), "%." " Together, the first two principal components capture",
                round((explained_variance[0] + explained_variance[1]) * 100, 2),
                 "%" " of the original variance.")






        ### PCA LOADINGS

        # Create a dataframe of the PCA loadings, each row represents a principal component, each column represents an original feature
        loadings_df = pd.DataFrame(
            pca.components_,
            columns = feature_names,
            index = [f'PC{i+1}' for i in range(pca.n_components_)]
        )

        # Display the loadings
        st.divider()
        st.subheader("PCA Loadings")
        st.dataframe(loadings_df)





        ### PCA LOADINGS CHART

        # Set up positions for the horizontal bars
        features = loadings_df.columns.tolist()
        y_pos = np.arange(len(features))
        bar_height = 0.3
        fig, ax = plt.subplots(figsize=(10, 10))




        # Plot PC1 and PC2 loadings side by side for each feature
        ax.barh(y_pos + bar_height/2, loadings_df.loc['PC1'],
                bar_height, label='PC1', color='royalblue', edgecolor='none')

        ax.barh(y_pos - bar_height/2, loadings_df.loc['PC2'],
                bar_height, label='PC2', color='coral', edgecolor='none')



        # Label the axes and graph
        ax.set_yticks(y_pos)
        ax.set_yticklabels(features)
        ax.set_xlabel('Loading Weight')
        ax.set_title('PCA Loadings')
        # Add a reference line at 0 to separate positive and negative loadings
        ax.axvline(0, color='grey', linewidth=0.8)
        ax.legend(loc='upper right', frameon=True)
        ax.invert_yaxis()
        ax.grid(axis='x')
        ax.set_frame_on(False)
        plt.tight_layout()
        st.pyplot(plt.gcf())
        plt.close()






        ### UNDERSTANDING THE LOADINGS

        st.divider()
        st.subheader("Understanding the Loadings")

        st.write("The loadings show how much each original feature contributes" \
                " to each principal component." " Features with larger absolute loading values have a greater" \
                " influence on that principal component." " Positive and negative loadings indicate the direction of" \
                " each feature's contribution." "The graph compares the loadings of PC1 and PC2, while" \
                 " the table includes all", n_components,
                " selected principal components.")




        ### VARIANCE EXPLAINED BY EACH COMPONENT

        st.divider()
        st.subheader("Variance Explained by Each Component")


        # Fit PCA using the maximum number of possible components
        pca_full = PCA(n_components  =max_components).fit(X_std)
        # Define the range of principal components
        components = range(1, len(pca_full.explained_variance_ratio_) + 1)

         # Plot the variance explained by each component
        plt.figure(figsize=(8,6))
        plt.bar(components, pca_full.explained_variance_ratio_, color='teal')

        # Label the axes and graph
        plt.xlabel("Principal Component")
        plt.ylabel("Variance Explained")
        plt.title("Variance Explained by Each Principal Component")
        plt.xticks(components)
        plt.grid(True, axis='y')
        st.pyplot(plt.gcf())
        plt.close()




        ### UNDERSTANDING EXPLAINED VARIANCE

        st.divider()
        st.subheader("Understanding Explained Variance")

        # Explain how to interpret the bar plot
        st.write("Each bar shows the proportion of the original variance" \
             " explained by a principal component. The goal of PCA is to" \
             " retain as much variance as possible while using fewer dimensions." \
             " A common approach is to select the fewest number of components" \
             " that together explain at least 90""%" " of the original variance." \
             " The", n_components, "selected principal components explain",
             round(sum(explained_variance) * 100, 2),
             "%" "of the original variance.")