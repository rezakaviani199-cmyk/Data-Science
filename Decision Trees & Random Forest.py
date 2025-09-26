from sklearn.ensemble import RandomForestClassifier
clf = RandomForestClassifier().fit(X_train, y_train)
print("RF Accuracy:", clf.score(X_test, y_test))
