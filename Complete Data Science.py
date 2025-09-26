# Complete Data Science Bootcamp 2025 - Sample Notebook
# هر بخش یک سلول جدا

# --- بخش 1: Python Basics ---
from tensorflow.keras import layers, models
import tensorflow as tf
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LinearRegression
import sympy as sp
import random
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np


def square_numbers(nums):
    return [x**2 for x in nums]


print(square_numbers([1, 2, 3, 4]))

# --- بخش 2: NumPy ---
a = np.array([[1, 2, 3], [4, 5, 6]])
print("Matrix:\n", a)
print("Transpose:\n", a.T)

# --- بخش 3: Pandas ---
df = pd.DataFrame({'Name': ['Ali', 'Sara', 'Reza'], 'Age': [23, 29, 31]})
print(df.describe())

# --- بخش 4: Data Visualization ---
sns.histplot(df['Age'], kde=True)
plt.show()

# --- بخش 5: Statistics ---
data = np.random.normal(50, 10, 1000)
print("Mean:", np.mean(data))
print("Std:", np.std(data))

# --- بخش 6: Probability ---
trials = 10000
heads = sum([random.choice(['H', 'T']) == 'H' for _ in range(trials)])
print("P(Head) ≈", heads/trials)

# --- بخش 7: Linear Algebra ---
A = np.array([[2, 3], [1, 4]])
b = np.array([8, 10])
x = np.linalg.solve(A, b)
print("Solution:", x)

# --- بخش 8: Calculus ---
x = sp.Symbol('x')
f = x3 + 2*x2
print("f'(x) =", sp.diff(f, x))

# --- بخش 9: Machine Learning (Linear Regression) ---
X = np.array([[1], [2], [3], [4]])
y = np.array([2, 4, 6, 8])
model = LinearRegression().fit(X, y)
print("Prediction for 5:", model.predict([[5]]))

# --- بخش 10: Classification (Logistic Regression) ---
X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)
clf = LogisticRegression(max_iter=1000).fit(X_train, y_train)
print("Accuracy:", clf.score(X_test, y_test))

# --- بخش 11: Random Forest ---
clf = RandomForestClassifier().fit(X_train, y_train)
print("RF Accuracy:", clf.score(X_test, y_test))

# --- بخش 12: Clustering (KMeans) ---
X = np.random.rand(100, 2)
kmeans = KMeans(n_clusters=3).fit(X)
plt.scatter(X[:, 0], X[:, 1], c=kmeans.labels_)
plt.show()

# --- بخش 13: Deep Learning (Keras) ---
model = models.Sequential([
    layers.Dense(64, activation='relu', input_shape=(X_train.shape[1],)),
    layers.Dense(32, activation='relu'),
    layers.Dense(1)
])
model.compile(optimizer='adam', loss='mse', metrics=[
              tf.keras.metrics.RootMeanSquaredError()])

# ادامه سایر بخش ها در نوت بوک
