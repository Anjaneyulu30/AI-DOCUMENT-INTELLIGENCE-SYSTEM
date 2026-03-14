from PyPDF2 import PdfReader


class PDFService:

    def extract_text(self, file):

        reader = PdfReader(file.file)

        text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text

        return text