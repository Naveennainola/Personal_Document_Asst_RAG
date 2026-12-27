import textChunker
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

stModel = SentenceTransformerEmbeddingFunction(
    model_name = "all-MiniLM-L6-v2"
)

def embedText(chunks):
    embeddings = stModel(chunks)
    return 