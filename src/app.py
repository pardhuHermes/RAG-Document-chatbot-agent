## *Project 1 (help document):*
#1. create a AI agent for reading the help document and should be able to give answer the user with appropriate answer.
#2. Create a AI agent for Valiating the answer posted (maybe use a valiate button to run the validator agent)
#-----------------------------------------------------------------------------------------------------------------------

import streamlit as st
temp = 'answer_agent_input'
st.title('Answer and Validate Agent')

user_text = st.text_input('',placeholder='Ask anything...')

answer , validate = st.columns(2,divider=True)
with answer:
    pdf = st.file_uploader('Upload documents',width=330)
    if st.button('Ask',icon=":material/arrow_upward:",type='primary'):
        st.write('Answer Received')
with validate:
    answer_txt = st.text_area(
    "Text to Validate",
    "It was the best of times, it was the worst of times, it was the age of "
    "wisdom, it was the age of foolishness, it was the epoch of belief, it "
    "was the epoch of incredulity, it was the season of Light, it was the "
    "season of Darkness, it was the spring of hope, it was the winter of "
    "despair, (...)",
    height=129)
    if st.button('Validate',icon=":material/done_outline:",type='primary'):
        st.write("Validated")
