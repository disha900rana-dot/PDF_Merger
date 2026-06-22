from PyPDF2 import PdfWriter

merger = PdfWriter()

pdfs = []
n = int(input("Enter the number of PDF files to merge: "))

for i in range(0 , n):
    pdf_file_name = input(f"Enter the name of PDF file {i + 1}: ")
    pdfs.append(pdf_file_name)

for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-pdf.pdf")
merger.close()

# It might be possible that if you enter the name of pdf file it will show an error 
# at that moment firstly change directory  by cd <directory_path>
# or enter the name of file like : FOLDER_NAME/FILE_NAME.pdf ex : PDF_Merger/abc.pdf