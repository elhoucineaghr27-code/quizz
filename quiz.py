import streamlit as st
import json
import os
st.title("How Well Do You Know Me? 👀")
user_name = st.text_input("Enter your username:")

if user_name:
    st.write(f"Hello, {user_name}! Let's get started.")
    quiz_data = {
    "username": user_name,
    "questions": [
            {
                "question": "What is my favorite color?",
                "answer": st.text_input("Enter your favorite color:")
            },
            {
                "question": "What is my favorite food?", 
                "answer": st.text_input("Enter your favorite food:")
            },
            {
                "question": "What is my favorite hobby?",
                "answer": st.text_input("Enter your favorite hobby:")
            },
            {
                "question": "What is my favorite genre of  movie?",
                "answer": st.text_input("Enter your favorite genre of movie:")
            },
            {
                "question": "What is my favorite type of music?",
                "answer": st.text_input("Enter your favorite type of music:")
            },
            {
                "question": "What is my favorite sport?",
                "answer": st.text_input("Enter your favorite sport:")
            },
            {
                "question": "Which month is my birthday?",
                "answer": st.text_input("Enter your birthday month:")
            }

        ]
    }
    if st.button('create your quiz'):
        with open('quiz_data.json', 'w') as f:
            json.dump(quiz_data, f)
        st.success("Quiz created successfully!")
