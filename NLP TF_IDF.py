from sklearn.feature_extraction.text import TfidfVectorizer

corpus = ["I love AI", "AI loves data", "Data science is fun"]
vec = TfidfVectorizer()
X = vec.fit_transform(corpus)
print(X.toarray())
