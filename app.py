from pypdf import PdfMerger
import streamlit as st
import io

st.title("PDF Merger")

uploaded_files = st.file_uploader(
    "Upload PDFs",
    type="pdf",
    accept_multiple_files=True
)

if uploaded_files and len(uploaded_files) >= 2:

    merger = PdfMerger()

    for pdf in uploaded_files:
        merger.append(pdf)

    output_pdf = io.BytesIO()

    merger.write(output_pdf)
    merger.close()

    output_pdf.seek(0)

    st.download_button(
        "Download Merged PDF",
        output_pdf,
        "merged.pdf",
        "application/pdf"
    )