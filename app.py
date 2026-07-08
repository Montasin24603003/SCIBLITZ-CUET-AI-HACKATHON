import os
from flask import Flask, render_template, request, jsonify
import sqlite3
from werkzeug.utils import secure_filename
from utils.pdf_report import generate_report
from utils.blood_report import analyze_blood_report
from utils.predict import (
    predict_mri,
    predict_xray,
    predict_ecg
)
from utils.blood_report import extract_pdf_text
from utils.gemini_ai import ask_gemini
from database import create_database

create_database()
app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/mri")
def mri():
    return render_template("mri.html")

@app.route("/predict_xray", methods=["POST"])
def predict_xray_route():

    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"})

    file = request.files["image"]

    filename = secure_filename(file.filename)

    path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    file.save(path)

    result = predict_xray(path)

    return jsonify(result)

@app.route("/predict_ecg", methods=["POST"])
def predict_ecg_route():

    if "image" not in request.files:
        return "No image uploaded"

    file = request.files["image"]

    if file.filename == "":
        return "No file selected"

    filename = secure_filename(file.filename)

    path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    file.save(path)

    result = predict_ecg(path)

    return render_template("ecg.html", result=result)
@app.route("/predict_blood", methods=["POST"])
def predict_blood():

    if "report" not in request.files:
        return jsonify({"error": "No report uploaded"})

    file = request.files["report"]

    filename = secure_filename(file.filename)

    path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    file.save(path)

    report = analyze_blood_report(path)

    return jsonify({

        "result": "Blood Report Analysis",

        "report": report

    })
@app.route("/analyze_blood", methods=["POST"])
def analyze_blood():

    try:

        if "report" not in request.files:
            return jsonify({"analysis":"No PDF Uploaded"})

        file=request.files["report"]

        patient=request.form.get("patient","Unknown")

        filename=secure_filename(file.filename)

        path=os.path.join(app.config["UPLOAD_FOLDER"],filename)

        file.save(path)

        text=analyze_blood_report(path)

        print(text)

        if text.strip()=="":
            return jsonify({
                "analysis":"OCR could not read the PDF."
            })

        prompt=f"""
You are a senior physician.

Analyze this blood report.

{text}

Give:

1. Summary

2. Abnormal Values

3. Possible Disease

4. Risk Level

5. Recommendation
"""

        answer=ask_gemini(prompt)

        print(answer)

        save_blood(patient,answer)

        return jsonify({
            "analysis":answer
        })

    except Exception as e:

        print(e)

        return jsonify({
            "analysis":str(e)
        })
@app.route("/fracture")
def fracture():
    return render_template("fracture.html")

@app.route("/dashboard")
def dashboard():
    conn = sqlite3.connect("medvision.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM reports ORDER BY id DESC")

    reports = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM reports")

    total_reports = cursor.fetchone()[0]

    cursor.execute("""
        SELECT disease, COUNT(*) as total
        FROM reports
        GROUP BY disease
    """)

    diseases = cursor.fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        reports=reports,
        total_reports=total_reports,
        diseases=diseases
    )

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/predict_mri", methods=["POST"])
def predict_mri_route():

    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"})

    file = request.files["image"]

    filename = secure_filename(file.filename)

    path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    file.save(path)

    result = predict_mri(path)

    patient = request.form.get("patient", "Unknown")

    save_prediction(patient, result)

    report = generate_report(result)

    return jsonify({
        "result": result,
        "report": report
    })
@app.route("/ecg")
def ecg():
    return render_template("ecg.html")
@app.route("/blood")
def blood():
    return render_template("blood.html")
@app.route("/xray")
def xray():
    return render_template("xray.html")
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/send_message",methods=["POST"])

def send_message():

    name=request.form["name"]

    email=request.form["email"]

    subject=request.form["subject"]

    message=request.form["message"]

    save_contact(

        name,

        email,

        subject,

        message

    )

    return jsonify({

        "message":"✅ Message Sent Successfully!"

    })
@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")


@app.route("/ask_ai", methods=["POST"])
def ask_ai():

    question = request.form.get("question")

    if not question:
        return jsonify({
            "answer": "Please enter a question."
        })

    answer = ask_gemini(question)

    return jsonify({
        "answer": answer
    })
@app.route("/login",methods=["GET","POST"])
def login():

    return render_template("login.html")


@app.route("/register",methods=["GET","POST"])
def register():

    return render_template("register.html")
@app.route("/history")

def history():

    conn=sqlite3.connect("medvision.db")

    conn.row_factory=sqlite3.Row

    cur=conn.cursor()

    cur.execute("SELECT * FROM reports ORDER BY id DESC")

    reports=cur.fetchall()

    conn.close()

    return render_template("history.html",reports=reports)
@app.route("/download")

def download():

    data={

        "Disease":"Brain Tumor",

        "Confidence":"98.4%",

        "Recommendation":"Consult Neurologist"

    }

    create_pdf("report.pdf",data)

    return send_file("report.pdf",as_attachment=True)

def history():

    conn=sqlite3.connect("medvision.db")

    conn.row_factory=sqlite3.Row

    cur=conn.cursor()

    cur.execute("SELECT * FROM reports ORDER BY id DESC")

    reports=cur.fetchall()

    conn.close()

    return render_template("history.html",reports=reports)
def save_prediction(patient, result):

    conn = sqlite3.connect("medvision.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO reports (
            patient,
            disease,
            confidence,
            recommendation
        )
        VALUES (?, ?, ?, ?)
    """, (
        patient,
        result["prediction"],
        result["confidence"],
        result["recommendation"]
    ))
def save_contact(name,email,subject,message):

    conn=sqlite3.connect("medvision.db")

    cursor=conn.cursor()

    cursor.execute("""

    INSERT INTO contacts(

    name,

    email,

    subject,

    message

    )

    VALUES(?,?,?,?)

    """,(name,email,subject,message))

    conn.commit()

    conn.close()
UPLOAD_FOLDER = "static/uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
if __name__ == "__main__":
    app.run(debug=True)