import streamlit as st
import PyPDF2
import io

st.title("PDF Merger")

uploaded_files = st.file_uploader(
    "Upload PDFs",
    type="pdf",
    accept_multiple_files=True
)

if uploaded_files and len(uploaded_files) >= 2:

    merger = PyPDF2.PdfMerger()

    for pdf in uploaded_files:
        merger.append(pdf)

    output_pdf = io.BytesIO()

    merger.write(output_pdf)
    merger.close()

    output_pdf.seek(0)

    st.success("PDFs merged successfully!")

    st.download_button(
        label="Download Merged PDF",
        data=output_pdf,
        file_name="merged.pdf",
        mime="application/pdf"
    )

else:
    st.info("Please upload at least 2 PDF files.")