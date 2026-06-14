import PyPDF2

pdf_files = ['one.pdf', 'two.pdf']

merger = PyPDF2.PdfMerger()

for filename in pdf_files:
    with open(filename, 'rb') as pdf_file:
        merger.append(pdf_file)

merger.write('new_merged.pdf')
merger.close()