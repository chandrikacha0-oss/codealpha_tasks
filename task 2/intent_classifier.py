from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Training examples for different user intents
training_data = [
    ("How long does delivery take?", "delivery"),
    ("When will my parcel arrive?", "delivery"),
    ("How many days for shipping?", "delivery"),
    ("What is the delivery duration?", "delivery"),

    ("Where is my order?", "tracking"),
    ("Track my package", "tracking"),
    ("How can I check my shipment?", "tracking"),
    ("I want to know my order status", "tracking"),

    ("I want to return my product", "returns"),
    ("Can I get my money back?", "returns"),
    ("How do I exchange an item?", "returns"),
    ("What is your refund policy?", "returns"),

    ("Which payment methods are accepted?", "payment"),
    ("Can I pay using UPI?", "payment"),
    ("My payment failed", "payment"),
    ("Is online payment secure?", "payment"),

    ("I received a damaged item", "product_problem"),
    ("I received the wrong product", "product_problem"),
    ("Is there a product warranty?", "product_problem"),
    ("Is this product available?", "product_problem"),

    ("How can I contact support?", "customer_support"),
    ("I need help with my order", "customer_support"),
    ("How do I contact customer care?", "customer_support"),

    ("How can I cancel my order?", "order_management"),
    ("Can I change my delivery address?", "order_management"),
    ("Is my order confirmed?", "order_management"),

    ("How do I apply a coupon?", "offers"),
    ("Can I use a discount code?", "offers"),
    ("Are there any discounts?", "offers")
]

# Separate questions and intent labels
training_questions = [item[0] for item in training_data]
training_intents = [item[1] for item in training_data]

# Convert questions into numerical vectors
vectorizer = TfidfVectorizer(ngram_range=(1, 2))
X_train = vectorizer.fit_transform(training_questions)

# Train the intent classifier
classifier = LogisticRegression(max_iter=1000)
classifier.fit(X_train, training_intents)


def predict_intent(user_question):
    question_vector = vectorizer.transform([user_question])
    predicted_intent = classifier.predict(question_vector)[0]
    return predicted_intent