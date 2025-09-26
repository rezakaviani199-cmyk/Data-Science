from sklearn.ensemble import GradientBoostingClassifier
from sklearn.datasets import make_classification

X, y = make_classification(n_samples=500, n_features=20, random_state=42)
gb = GradientBoostingClassifier().fit(X, y)
print("Train Accuracy:", gb.score(X, y))
