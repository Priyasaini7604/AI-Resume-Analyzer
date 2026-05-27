from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import pdfplumber
from skill_extractor import extract_skills
from matcher import calculate_match_score
from missing_skills import find_missing_skills

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def extract_text_from_pdf(file_path):
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "AI Resume Parser Backend is running"})


@app.route("/upload-resume", methods=["POST"])
def upload_resume():
    if "resume" not in request.files:
        return jsonify({"error": "No resume file uploaded"}), 400

    file = request.files["resume"]

    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    if not file.filename.endswith(".pdf"):
        return jsonify({"error": "Only PDF files are allowed"}), 400

    file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(file_path)

    extracted_text = extract_text_from_pdf(file_path)
    skills=extract_skills(extracted_text)
    job_description = request.form.get("job_description", "")
    match_score = calculate_match_score(
        extracted_text,
        job_description
    )
    missing_skills = find_missing_skills(
    skills,
    job_description
)

    return jsonify({
        "message": "Resume uploaded successfully",
        "filename": file.filename,
        "skills":skills,
        "match_score": match_score,
        "missing_skills": missing_skills,
        "extracted_text": extracted_text
    })

#     missing_skills = find_missing_skills(skills,job_description
# )

#     print("======= DEBUG START =======")
#     print("Extracted resume skills:", skills)
#     print("Job description received:", job_description)
#     print("Missing skills:", missing_skills)
#     print("======= DEBUG END =======")


if __name__ == "__main__":
    app.run(debug=True)