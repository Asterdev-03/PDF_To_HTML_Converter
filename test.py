from flask import Flask, request, render_template_string, send_file
import fitz
import os

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>PDF → HTML Converter</title>
</head>
<body style="font-family: sans-serif;">
    <h2>Convert PDF to HTML</h2>
    <form action="/convert" method="post" enctype="multipart/form-data">
        <input type="file" name="pdf" accept="application/pdf" required>
        <button type="submit">Convert</button>
    </form>
    {% if html_ready %}
        <p><a href="{{ url }}">Download HTML</a></p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET"])
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route("/convert", methods=["POST"])
def convert():
    pdf_file = request.files["pdf"]
    pdf_path = "uploaded.pdf"
    html_path = "converted.html"

    pdf_file.save(pdf_path)

    # Convert PDF → HTML
    doc = fitz.open(pdf_path)
    html_content = ""
    for page in doc:
        html_content += page.get_text("html")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    return render_template_string(
        HTML_TEMPLATE, html_ready=True, url="/download"
    )

@app.route("/download")
def download():
    return send_file("converted.html", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
