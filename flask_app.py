from flask import Flask, render_template, request
import os

app = Flask(__name__)

# Create uploads folder if it doesn't exist
if not os.path.exists("uploads"):
    os.makedirs("uploads")

@app.route("/", methods=["GET", "POST"])
def upload():
    if request.method == "GET":
        return render_template("upload_pdf.html")

    elif request.method == "POST":
        file = request.files.get("pdf")

        if file and file.filename.endswith(".pdf"):
            file.save(os.path.join("uploads", file.filename))
            return "File uploaded successfully!"

        return render_template("upload_pdf.html", error_msg="Please upload a PDF file only.")

if __name__ == "__main__":
    app.run(debug=True)