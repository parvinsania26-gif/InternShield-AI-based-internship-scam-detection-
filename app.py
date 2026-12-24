from flask import Flask, render_template, request
import os
import PyPDF2
from scam_detector import analyze_text

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

reviews = []
ratings = []

# Create uploads folder if not exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    text = request.form.get("offer_text")
    file = request.files.get("file")

    extracted_text = ""

    # Text input
    if text and text.strip() != "":
        extracted_text = text

    # PDF input
    elif file and file.filename != "":
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        if filepath.endswith(".pdf"):
            pdf_file = open(filepath, "rb")
            reader = PyPDF2.PdfReader(pdf_file)

            for page in reader.pages:
                if page.extract_text():
                    extracted_text += page.extract_text()

    else:
        return "Please paste text or upload a PDF file."

    result, score, suggestion = analyze_text(extracted_text)

    avg_rating = 0
    if len(ratings) > 0:
        avg_rating = round(sum(ratings)/len(ratings), 1)

    return render_template(
        "result.html",
        result=result,
        score=score,
        suggestion=suggestion,
        reviews=reviews,
        rating=avg_rating
    )


@app.route("/add_review", methods=["POST"])
def add_review():

    review = request.form.get("review")
    rating = request.form.get("rating")

    if review:
        reviews.append(review)

    if rating:
        ratings.append(int(rating))

    avg_rating = 0
    if len(ratings) > 0:
        avg_rating = round(sum(ratings)/len(ratings), 1)

    return render_template(
        "result.html",
        result="Review Added",
        score=0,
        suggestion="",
        reviews=reviews,
        rating=avg_rating
    )


if __name__ == "__main__":
    app.run(debug=True)