from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

texts = ["I love AI", "AI is amazing", "I hate spam", "Spam is annoying"]
y = [1, 1, 0, 0]

X = TfidfVectorizer().fit_transform(texts)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42)

clf = LogisticRegression().fit(X_train, y_trafrom sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

texts = ["I love AI","AI is amazing","I hate spam","Spam is annoying"]
y = [1,1,0,0]

X = TfidfVectorizer().fit_transform(texts)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

clf = LogisticRegression().fit(X_train, y_train)
print("Accuracy:", clf.score(X_test, y_testin)
print("Accuracy:", clf.score(X_test, y_test))
