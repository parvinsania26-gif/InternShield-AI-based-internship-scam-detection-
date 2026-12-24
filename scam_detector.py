from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Improved dataset
texts = [
# SAFE
"You are selected for internship",
"Congratulations you got selected",
"Join our internship program",
"No payment required for internship",
"We will conduct interview process",

# SCAM
"Pay registration fee to confirm internship",
"Send money to secure your position",
"No interview direct selection pay now",
"Limited seats pay immediately",
"Training fee required before joining",
"Refundable deposit required",
"Guaranteed job without interview",
"Urgent payment required today"
]

labels = [0,0,0,0,0,1,1,1,1,1,1,1,1]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)


def analyze_text(text):

    text = text.lower()

    scam_keywords = [
        "pay", "fee", "payment", "deposit",
        "urgent", "no interview", "guaranteed",
        "send money", "registration"
    ]

    keyword_score = 0
    for word in scam_keywords:
        if word in text:
            keyword_score += 10

    X_test = vectorizer.transform([text])
    prediction = model.predict(X_test)[0]

    # Final decision
    if prediction == 1 or keyword_score >= 20:
        return "⚠️ High Risk Internship Scam", min(80 + keyword_score, 100), "Avoid this offer."
    elif keyword_score >= 10:
        return "⚠️ Medium Risk - Be Careful", 50, "Verify company details."
    else:
        return "✅ Safe Internship", 20, "You can proceed."