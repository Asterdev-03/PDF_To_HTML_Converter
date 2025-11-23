from flask import Flask, request, render_template_string, send_file
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io
import os
import uuid

app = Flask(__name__)

# Directory to store page images
IMG_DIR = "images"
os.makedirs(IMG_DIR, exist_ok=True)

HTML_FILE = "converted.html"

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>PDF → HTML Converter</title>
    <style>
        body { font-family: sans-serif; }
        .page { margin-bottom: 40px; position: relative; }
        .ocr-text {
            position: absolute;
            top:0;
            left:0;
            width:100%;
            height:100%;
            color: transparent; /* invisible but selectable */
            background: transparent;
            white-space: pre-wrap;
            font-size: 12pt;
        }
        img { width: 100%; display: block; }
    </style>
</head>
<body>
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
    pdf_file.save(pdf_path)

    doc = fitz.open(pdf_path)
    html_content = ["<html><body>"]

    for i, page in enumerate(doc):
        # Try extracting text normally
        page_html = page.get_text("html").strip()

        if page_html:
            # Page has real text
            html_content.append(f'<div class="page">{page_html}</div>')
        else:
            # Page has no text → OCR fallback
            pix = page.get_pixmap()
            img = Image.open(io.BytesIO(pix.tobytes()))
            text = pytesseract.image_to_string(img)

            # Save page image
            page_id = str(uuid.uuid4())
            img_filename = f"{page_id}.png"
            img_path = os.path.join(IMG_DIR, img_filename)
            img.save(img_path)

            # Overlay OCR text
            html_content.append(f'''
            <div class="page">
                <img src="{img_path}">
                <div class="ocr-text">{text}</div>
            </div>
            ''')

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
    # Make sure Tesseract OCR is installed and in PATH
    app.run(debug=True)
