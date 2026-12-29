import chromadb
import embedChunks

client = chromadb.PersistentClient("./vectorDB")
print("Client Created!")


def create_Collection(collectionName) -> any:

    if collectionName is None:
        print("Please provide valid collection name!!!!")
        return

    print("Creating collection")
    collection = client.create_collection(
        name = collectionName,
        metadatas = {
            "description": f"This is a collection with name {collectionName}"
        }
    )
    print("Collection created!!")
    return collection


def store_Chunks(collection, chunks, embeddings):

    if collection is None:
        print("Collection not Found!")
        return
    elif len(chunks) == 0:
        print("Zero chunks received, cannot store!!")
        return
    elif len(embeddings) == 0:
        print("Zero embeddings received, cannot store along with chunks")
        return
    elif len(chunks) != len(embeddings):
        print("Number of chunks does not equals number of embeddings received!!")
        return

    else:
        print("Chunks inserting.")
        collection.upsert(
            documents = chunks,
            embeddings = embeddings,
            ids = [f"Chunk_{i}" for i in range(1, len(chunks)+1)]
        )
        print("Chunks inserted.")


def store_Chunks(collection, chunks):

    if collection is None:
        print("Collection not Found!")
        return
    elif len(chunks) == 0:
        print("Zero chunks received, cannot store!!")
        return
    else:
        print("Chunks inserting.")
        collection.upsert(
            documents = chunks,
            embedding_function = embedChunks.stModel,
            ids = [f"Chunk_{i}" for i in range(1, len(chunks)+1)]
        )
        print("Chunks inserted.")


def retrieve_Docs(collection, query):

    if query is None:
        print("User query not found!!")
        return
    
    print("User Query embedding started.")
    query_embedding = embedChunks.stModel(query)
    print("User Query embedding completed.")

    result = collection.query(
        query_embedding = query_embedding,
        n_results = 3,
        includes = ["distances","documents"]
    )

    return result.documents


    


