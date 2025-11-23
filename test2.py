from flask import Flask, request, render_template_string, send_file
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io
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

HTML_FILE = "converted.html"

@app.route("/", methods=["GET"])
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route("/convert", methods=["POST"])
def convert():
    pdf_file = request.files["pdf"]
    pdf_path = "uploaded.pdf"
    pdf_file.save(pdf_path)

    doc = fitz.open(pdf_path)
    html_content = ["<html><body>"]

    for page in doc:
        # Extract HTML text from page
        page_html = page.get_text("html")
        if page_html.strip():
            # Page has selectable text
            html_content.append(page_html)
        else:
            # Page has no text → OCR fallback
            pix = page.get_pixmap()
            img = Image.open(io.BytesIO(pix.tobytes()))
            text = pytesseract.image_to_string(img)
            html_content.append(f'<div style="white-space: pre-wrap;">{text}</div>')

    html_content.append("</body></html>")

    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write("".join(html_content))

    return render_template_string(
        HTML_TEMPLATE, html_ready=True, url="/download"
    )

@app.route("/download")
def download():
    return send_file(HTML_FILE, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
