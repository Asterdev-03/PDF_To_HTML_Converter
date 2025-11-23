import fitz  # PyMuPDF
import tkinter as tk
from tkinter import filedialog
import os

def convert_pdf_to_html():
    pdf_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
    if not pdf_path:
        return

    html_path = os.path.splitext(pdf_path)[0] + ".html"

    doc = fitz.open(pdf_path)
    html = ""

    for page in doc:
        html += page.get_text("html")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)

    print("Converted to:", html_path)

root = tk.Tk()
root.title("PDF → HTML Converter (Isolated)")

btn = tk.Button(root, text="Select PDF and Convert", command=convert_pdf_to_html)
btn.pack(padx=20, pady=20)

root.mainloop()
