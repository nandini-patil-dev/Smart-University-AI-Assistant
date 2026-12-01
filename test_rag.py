from src.rag_pipeline import index_pdf, ask_question


# Step 1: Index a PDF

total = index_pdf(
    "data/documents/Generative_AI_Syllabus.pdf"
)

print("Chunks stored:", total)


# Step 2: Ask a question

question = "What topics are covered in Unit IV?"

result = ask_question(question)
s

print("\nAI ANSWER:")
print(result["answer"])


print("\nSOURCE DOCUMENTS:")

for source in result["sources"]:

    print(
        source["document"],
        "Page:",
        source["page"]
    )
