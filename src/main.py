import textChunker, embedChunks, vectorStore
import random as rand
import llm

global collection

def askPDF():
    """This function will ask users to enter the path where their document is placed"""

    path = input("Please provide the path of your document")
    chunks = textChunker.chunkText(path)

    if chunks is None:
        return False
    
    embeddings = embedChunks.embedChunks(chunks)

    if embeddings is None:
        return False

    collection = vectorStore.create_Collection(f"Collection_{rand.randint(1,10)}")

    if collection is None:
        return False
    
    vectorStore.store_Chunks(collection, chunks, embeddings)
    return True

def handleQueries():

    flag = askPDF()
    while True:
        if not flag:
            print("Something went wrong!")
        else:
            bool = llm.rag(collection)
            if bool==True:
                break
    return True


if __name__ == "__main__":

    while True:

        print("----- MENU -----")
        print("1. Ask Questions")
        print("2. Store Document")
        print("3. Exit")
        val = int(input("Enter a number from the Menu"))

        if val not in [1,2,3]:
            print("Invalid option!")
            continue
        
           
        if val == 1:
            bool = handleQueries()
            if bool is True:
                continue
        
        elif val == 2:
            bool = askPDF()
            if bool is True:
                print("Document stored successfully!!!")
                continue
        elif val == 3:
            break

    print("---- Thank You ----")