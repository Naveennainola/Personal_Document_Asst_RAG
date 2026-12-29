from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

stModel = SentenceTransformerEmbeddingFunction(
    model_name = "all-MiniLM-L6-v2"
)

def embedChunks(chunks) -> list[list[float]]:

    if len(chunks)==0:
        print("No chunks received.")
        return
    
    print("Embedding started!")
    embeddings = stModel(chunks)
    print("Embedding completed!!")

    return embeddings