from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from intent_classifier import training_data

# 1. Separate questions and intent labels
questions = [item[0] for item in training_data]
intents = [item[1] for item in training_data]

# 2. Split training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    questions,
    intents,
    test_size=0.30,
    random_state=42,
    stratify=intents
)

# 3. Convert text into numerical vectors
vectorizer = TfidfVectorizer(ngram_range=(1, 2))

X_train_vectors = vectorizer.fit_transform(X_train)
X_test_vectors = vectorizer.transform(X_test)

# 4. Train the model
model = LogisticRegression(max_iter=1000)
model.fit(X_train_vectors, y_train)

# 5. Predict intents
predictions = model.predict(X_test_vectors)

# 6. Display evaluation results
print("\n===== INTENT CLASSIFIER EVALUATION =====")

print("\nAccuracy:")
print(accuracy_score(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))