# **PDF → HTML Converter with Selectable Text**

This Flask application converts PDFs (both text-based and scanned) into HTML with **selectable text**.

* **Text-based PDFs** → extracted as HTML directly.
* **Scanned PDFs** → OCR text is overlaid on page images so it’s selectable.

---

## **1. Dependencies**

### **Python Packages**

You need Python 3.8+ and the following packages:

```bash
pip install flask PyMuPDF pytesseract pillow
```

* `flask` → web framework
* `PyMuPDF` (`fitz`) → read PDF and extract text
* `pytesseract` → OCR engine
* `pillow` → image handling

---

### **System Dependencies (Tesseract OCR)**

#### **Linux (Ubuntu/Debian)**

```bash
sudo apt update
sudo apt install tesseract-ocr tesseract-ocr-eng
```

#### **Linux (Arch)**

```bash
sudo pacman -S tesseract tesseract-data-eng
```

#### **macOS**

```bash
brew install tesseract
```

#### **Windows**

1. Download the Tesseract installer:
   [https://github.com/tesseract-ocr/tesseract/releases](https://github.com/tesseract-ocr/tesseract/releases)
2. Install it and **add Tesseract to your system PATH**.
3. Test installation:

```cmd
tesseract --version
```

---

## **2. Folder Structure**

Place the Flask app in a folder, for example:

```
pdf_to_html/
├─ app.py
├─ images/       # This will store extracted page images
```

The app will automatically create the `images` folder if it doesn’t exist.

---

## **3. Running the App**

1. Navigate to the project folder:

```bash
cd pdf_to_html
```

2. Run the Flask app:

```bash
python app.py
```

3. Open your browser and go to:

```
http://127.0.0.1:5000
```

4. Upload a PDF and click **Convert**.

* The HTML file will be saved as `converted.html` in the same folder.
* If your PDF contains scanned pages, page images will be saved in `images/`.

5. You can **download the HTML** using the link on the web page.

---

## **4. Features**

* Works with **any PDF** (text or scanned).
* **Selectable text** in the browser.
* Generates HTML with **page images + overlay OCR text**.
* No OS-specific dependencies—works on **Linux, Windows, macOS**.
* Minimal external dependencies (Python packages + Tesseract OCR).

---

## **5. Notes**

* For large PDFs, the conversion may take some time because OCR is performed on each page.
* Ensure Tesseract is installed and accessible in your PATH.
* The OCR text is **invisible but selectable**, mimicking searchable PDFs.

---

