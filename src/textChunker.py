from pypdf import PdfReader
import os
from langchain_text_splitters import RecursiveCharacterTextSplitter


text_splitter = RecursiveCharacterTextSplitter(
        separators = ["\n\n", "\n", ".", "!", "?", " "],
        chunk_size = 1024,
        chunk_overlap = 128,
        length_function = len
    )

def load_text(path) -> str:
    
    PATH = path
    pdf = PdfReader(PATH)
    print("PDF loaded")

    text = """"""
    for page in pdf.pages:
        text += page.extract_text()
    print("Text extracted from the pdf")

    return text

def chunkText(path) -> list[str]:

    if not os.path.exists(path):
        print("Path does not exist")
        return

    text = load_text(path)

    print("Chunking started!!")
    chunks = text_splitter.split_text(text)
    print(f"Text chunking completed. Total chunks: {len(chunks)}")
    
    return chunks