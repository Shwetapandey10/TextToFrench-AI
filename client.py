import streamlit as st
import requests

def get_groq_response(input_text):
    json_body = {
        "input": {
            "text": input_text,
            "language": "french"
        }
    }
    response = requests.post(
        "http://127.0.0.1:8000/chain/invoke",
        json=json_body,
        headers={"Content-Type": "application/json"}
    )
    if response.status_code == 200:
        return response.json()["output"]
    else:
        return f"Error {response.status_code}: {response.text}"

st.title("LLM Application Using LCEL")
input_text = st.text_input("Enter the text you want to convert to french")

if input_text:
    result = get_groq_response(input_text)
    st.write(result)