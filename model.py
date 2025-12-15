import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

df = pd.read_csv(
    "dataset/spam.csv",
    sep="\t",
    header=None,
    names=["label", "text"],
    encoding="latin-1"
)

df["label"] = df["label"].map({"ham": 0, "spam": 1})

vectorizer = TfidfVectorizer(stop_words="english")
X_vec = vectorizer.fit_transform(df["text"])

model = MultinomialNB()
model.fit(X_vec, df["label"])


def predict_message(message):
    vec = vectorizer.transform([message])
    return "SPAM" if model.predict(vec)[0] == 1 else "HAM"
