import json
import re
import nltk

from pathlib import Path
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from intent_classifier import predict_intent


# 1. Load FAQ dataset
BASE_DIR = Path(__file__).resolve().parent
FAQ_FILE = BASE_DIR / "data" / "faqs.json"

with open(FAQ_FILE, "r", encoding="utf-8") as file:
    faqs = json.load(file)


# 2. NLP text preprocessing
stop_words = set(stopwords.words("english"))

def preprocess_text(text):
    text = text.lower()
    words = re.findall(r'\b[a-z]+\b', text)

    filtered_words = [
        word for word in words
        if word not in stop_words
    ]

    return " ".join(filtered_words)


# 3. Extract FAQ questions
questions = [faq["question"] for faq in faqs]

processed_questions = [
    preprocess_text(question)
    for question in questions
]


# 4. Convert FAQ questions into TF-IDF vectors
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(processed_questions)


# 5. Identify intent for every FAQ
faq_intents = [
    predict_intent(question)
    for question in questions
]


# 6. Find the best matching FAQ
def get_answer(user_question):

    processed_query = preprocess_text(user_question)

    if not processed_query.strip():
        return "Please enter a valid question."

    # Predict user intent
    user_intent = predict_intent(user_question)

    print("Detected Intent:", user_intent)

    # Find FAQs with matching intent
    matching_indices = [
        i for i, intent in enumerate(faq_intents)
        if intent == user_intent
    ]

    # Match within the predicted intent
    if matching_indices:

        query_vector = vectorizer.transform([processed_query])

        matching_vectors = faq_vectors[matching_indices]

        similarities = cosine_similarity(
            query_vector,
            matching_vectors
        )

        best_match_position = similarities.argmax()
        best_score = similarities[0][best_match_position]

        if best_score >= 0.20:
            best_index = matching_indices[best_match_position]
            return faqs[best_index]["answer"]

    # Fallback: Search all FAQs
    query_vector = vectorizer.transform([processed_query])

    similarities = cosine_similarity(
        query_vector,
        faq_vectors
    )

    best_match_index = similarities.argmax()
    best_score = similarities[0][best_match_index]

    if best_score < 0.20:
        return "Sorry, I couldn't find a suitable answer."

    return faqs[best_match_index]["answer"]


# 7. Terminal chatbot
if __name__ == "__main__":

    print("\n===== PRODUCT FAQ CHATBOT =====")
    print("Ask your product-related questions.")
    print("Type 'exit' to stop.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower().strip() == "exit":
            print("Chatbot: Thank you! Have a nice day.")
            break

        response = get_answer(user_input)

        print("Chatbot:", response)