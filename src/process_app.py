from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv
import tempfile
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.chains.summarize import load_summarize_chain


load_dotenv()
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")


def pdf_loader(uploaded_file):
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(uploaded_file.getvalue())
            temp_path = temp_file.name
        loader = PyPDFLoader(temp_path)
        docs = loader.load()
        return docs
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

def chunking(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=200
    )
    chunks = text_splitter.split_documents(documents)
    return chunks


def chaining(context,question):
    prompt = ChatPromptTemplate.from_messages([
        ("system","""You are a expert in Document Reading ; Don't give anything other things;
         Be specify to this Context only-> {context} """),
        ("user","This is my question->{question}")
    ])
    llm = ChatOpenAI(
        model = 'gpt-6-luna',
        temperature = 1,
        )
    parser = StrOutputParser()

    chain = prompt | llm | parser

    return chain 

def invocation(chain,question,context):
    return chain.invoke({
        "context": context,
        "question": question
        })
