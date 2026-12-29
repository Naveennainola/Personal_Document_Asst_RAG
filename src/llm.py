from langchain_core.prompts import ChatPromptTemplate
from langchain.messages import SystemMessage, HumanMessage
from langchain.chat_models import init_chat_model
import vectorStore

def rag(collection):

    llm = init_chat_model(
        model = "llama3.2:1b",
        model_provider = "Ollama",
        temperature = 0.7
    )
    userQuery = str(input("Ask me any question you have in the document you've uploaded."))

    relevantDocs = vectorStore.retrieve_Docs(collection, userQuery)

    humanPrompt = HumanMessage(userQuery)
    systemPrompt = SystemMessage(content = ["You are a helpful assistant who provide a structured responses to any query only based on the context provided to you. If the user says he wants to exit then return an output only \"Thank You\" ", relevantDocs])
    messages = [humanPrompt, systemPrompt]

    for chunk in llm.stream(messages):
        print(chunk.text)
        if chunk.text == "Thank You":
            return False
    return True
