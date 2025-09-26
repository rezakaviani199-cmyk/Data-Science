from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

X = np.random.rand(100, 2)
kmeans = KMeans(n_clusters=3).fit(X)
plt.scatter(X[:, 0], X[:, 1], c=kmeans.labels_)
plt.show()
