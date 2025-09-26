from sklearn.metrics import confusion_matrix, classification_report, mean_squared_error

# Classification
y_true = [0, 1, 0, 1, 1]
y_pred = [0, 0, 0, 1, 1]
print("Confusion Matrix:\n", confusion_matrix(y_true, y_pred))
print("Classification Report:\n", classification_report(y_true, y_pred))

# Regression
y_true = [2.5, 0.0, 2.1]
y_pred = [3.0, -0.1, 2.0]
print("RMSE:", mean_squared_error(y_true, y_pred, squared=False))
