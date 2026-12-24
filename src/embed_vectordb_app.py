from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
import os 
from dotenv import load_dotenv

load_dotenv()
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")

embeddings = OpenAIEmbeddings(model='text-embedding-3-small')

def document_embedding(docs):
    vectorstore = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        collection_name="my_pdf",
        persist_directory= './chroma.db'
        )
    return vectorstore

def vector_retrival():
    vectorstore = Chroma(
    collection_name="pdf_chatbot",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
        )
    return vectorstore

def retrive(vectorstore,user_text):
    loaded_retriver = vectorstore.as_retriever(
        search_type = 'mmr',
        search_kwargs = {'k':3}
    )
    results = loaded_retriver.invoke(user_text)
    return results

