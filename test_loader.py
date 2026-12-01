from src.document_loader import load_pdf

file_path = "data/documents/Generative_AI_Syllabus.pdf"

pages = load_pdf(file_path)

for page in pages:

    print("Page:", page["page"])

    print(page["text"][:300])

    print("----------------")