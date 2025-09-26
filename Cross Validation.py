from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LogisticRegression

clf = LogisticRegression(max_iter=1000)
scores = cross_val_score(clf, X, y, cv=5)
print("Mean Accuracy:", scores.mean())
