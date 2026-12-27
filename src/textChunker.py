import pypdf, os
from langchain_text_splitters import RecursiveCharacterTextSplitter

print("File loading")
text_splitter = RecursiveCharacterTextSplitter(
        separators = ["\n\n", "\n", ".", "!", "?", " "],
        chunk_size = 1024,
        chunk_overlap = 128,
        length_function = len
    )

def load_text(path) -> str:
    
    PATH = path
    pdf = pypdf.PdfReader(PATH)
    print("PDF loaded")

    text = pdf.extact_text()
    print("Text extracted from the pdf")

    return text

def chunkText(path) -> list[str]:

    if not os.exists(path):
        print("Path does not exist")
        return

    text = load_text(path)
    chunks = text_splitter.split_text(text)
    print(f"Text chunking completed. Total chunks: {len(chunks)}")

    return chunks

print("File loaded!!")