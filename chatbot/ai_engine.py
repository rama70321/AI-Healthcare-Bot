
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Emergency keywords
emergency_keywords = [
    "chest pain",
    "difficulty breathing",
    "cannot breathe",
    "can't breathe",
    "severe bleeding",
    "unconscious",
    "stroke"
]

# Healthcare questions and answers
faq_data = [
    ("What is fever?",
     "Fever can have many causes. Rest, drink fluids, and monitor your symptoms. Consult a healthcare professional if it persists or becomes severe."),

    ("What causes fever?",
     "Fever can occur due to infections or other conditions. Consult a healthcare professional to understand its cause."),

    ("What is headache?",
     "Headaches can have different causes. Seek medical advice if the headache is sudden, severe, or unusual."),

    ("What is common cold?",
     "A common cold may cause a runny nose, sneezing, and sore throat. Rest and drink enough fluids."),

    ("Why is drinking water important?",
     "Drinking enough water helps maintain hydration and supports normal body functions."),

    ("What is diabetes?",
     "Diabetes is a condition that affects how the body regulates blood glucose. Consult a healthcare professional for personal medical information."),

    ("Tell me about diabetes",
     "Diabetes is a condition that affects how the body regulates blood glucose. Consult a healthcare professional for personal medical information."),

    ("Explain diabetes",
     "Diabetes is a condition that affects how the body regulates blood glucose. Consult a healthcare professional for personal medical information."),

    ("What is healthy food?",
     "A balanced diet includes fruits, vegetables, whole grains, and protein sources."),

    ("How can I sleep better?",
     "Maintain a regular sleep schedule and keep your sleeping environment comfortable."),


    ("What is blood pressure?",
     "Blood pressure measures the force of blood against artery walls."),

    ("Why is exercise important?",
     "Exercise helps improve fitness, muscle strength, and heart health."),

    ("What is a balanced diet?",
     "A balanced diet includes fruits, vegetables, whole grains, and protein."),

    ("How can I sleep better?",
     "Follow a regular sleep schedule and maintain a comfortable sleeping environment."),

    ("How can I maintain good hygiene?",
     "Wash your hands regularly and maintain personal cleanliness.")

]

# Extract questions
questions = [item[0] for item in faq_data]

# Convert questions into numerical values
vectorizer = TfidfVectorizer(stop_words="english")
faq_vectors = vectorizer.fit_transform(questions)


def get_bot_response(user_message):

    message = user_message.lower().strip()

    if not message:
        return "Please enter a question."

    # Check emergencies first
    for keyword in emergency_keywords:
        if keyword in message:
            return (
                "This may be a medical emergency. "
                "Please contact local emergency services "
                "or go to the nearest emergency department immediately."
            )

    # Greeting responses
    if message in ["hello", "hi", "hey"]:
        return "Hello! Welcome to AI Healthcare Bot. How can I help you?"

    # Convert user question into a numerical vector
    user_vector = vectorizer.transform([message])

    # Compare the question with stored questions
    scores = cosine_similarity(user_vector, faq_vectors)[0]

    # Find the closest matching question
    best_index = scores.argmax()
    best_score = scores[best_index]

    # Check whether the match is good enough
    if best_score < 0.35:
        return (
            "Sorry, I don't have enough information to answer that question. "
            "Please consult a qualified healthcare professional."
        )

    return faq_data[best_index][1]
