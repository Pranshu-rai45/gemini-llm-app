from dotenv import load_dotenv
load_dotenv()
from narwhals import when
import streamlit as st
import os
from PIL import Image
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model =genai.GenerativeModel("gemini-3.5-flash")
def get_gemini_response(input,image):
     if input!="":
        response = model.generate_content([input,image])
     else:
       response = model.generate_content([image])
     return response.text


st.set_page_config(page_title="Gemini Image Demo")
st.header("Gemini LLM Application")
input=st.text_input("Input  prompt:",key="input")

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
image = ""
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)



submit = st.button("Tell me about the image :")


#  when submit is clicked
if submit:
    response = get_gemini_response(input,image)
    st.subheader("The Response is ")
    st.write(response)