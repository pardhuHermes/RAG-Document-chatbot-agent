## *Project 1 (help document):*
#1. create a AI agent for reading the help document and should be able to give answer the user with appropriate answer.
#2. Create a AI agent for Valiating the answer posted (maybe use a valiate button to run the validator agent)
#-----------------------------------------------------------------------------------------------------------------------

import streamlit as st
from process_app import pdf_loader,invocation , chunking ,chaining 
from embed_vectordb_app import document_embedding,retrive, vector_retrival
st.title('Answer and Validate Agent')

# user_file = st.file_uploader(label='upload')
# if user_file:
#     loaded_docs = pdf_loader(user_file)
#     loaded_chunks = chunking(loaded_docs)
#     text = chunk_to_text(loaded_chunks)
#     st.write(text)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# Get new user input
if user_input := st.chat_input("Ask something...",accept_file=True,file_type=["pdf"]):
    if user_input:
        st.spinner("Processing...")
        question = user_input.text
        uploaded_file = user_input.files
        if uploaded_file:
            loaded_docs = pdf_loader(uploaded_file[0])
            loaded_chunks = chunking(loaded_docs)
            vector = document_embedding(loaded_chunks)
        vector = vector_retrival()
        context = retrive(vector,question)

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)  

    ## Response by LLM
    chain = chaining(context,question)
    response = invocation(chain,question,context)

    # Store assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    with st.chat_message("assistant"):
        st.write(response)

