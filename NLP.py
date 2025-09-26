from sklearn.feature_extraction.text import CountVectorizer
texts = ["I love AI", "AI is the future", "I hate spam"]
y = [1, 1, 0]
vec = CountVectorizer()
X = vec.fit_transform(texts)
print(X.toarray())
