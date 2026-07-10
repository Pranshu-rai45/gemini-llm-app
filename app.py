from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-3.5-flash")


def get_gemini_response(question):
    response = model.generate_content(question)
    return response.text


# ---------- Page config ----------
st.set_page_config(page_title="Aperture · Q&A", page_icon="◎", layout="centered")

# ---------- Fonts + Global CSS ----------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;500&display=swap');

    #MainMenu, footer, header {visibility: hidden;}

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        color: #edeae3;
    }

    .stApp {
        background-color: #14161d;
        background-image:
            radial-gradient(circle at 20% 0%, rgba(232, 163, 61, 0.07), transparent 45%),
            radial-gradient(circle at 80% 100%, rgba(79, 140, 255, 0.05), transparent 45%);
        max-width: 720px;
        margin: 0 auto;
    }

    .eyebrow {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        letter-spacing: 0.15em;
        color: #e8a33d;
        text-align: center;
        text-transform: uppercase;
        margin-top: 1.5rem;
        margin-bottom: 0.4rem;
    }

    h1.title {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 2.6rem;
        text-align: center;
        color: #f4f2ed;
        margin: 0 0 0.3rem 0;
        letter-spacing: -0.02em;
    }

    .subtitle {
        text-align: center;
        color: #8b92a2;
        font-size: 1rem;
        margin-bottom: 2.5rem;
    }

    .field-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #8b92a2;
        margin-bottom: 0.5rem;
    }

    /* ---------- Console-style input ---------- */
    .stTextInput>div>div {
        background-color: #1a1d24;
        border: 1px solid #2a2d36;
        border-radius: 8px;
    }
    .stTextInput>div>div>input {
        background-color: transparent;
        border: none;
        color: #edeae3;
        padding: 0.9rem 1rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.95rem;
    }
    .stTextInput>div>div:focus-within {
        border-color: #e8a33d;
        box-shadow: 0 0 0 1px #e8a33d;
    }

    .stButton>button {
        width: 100%;
        background-color: #e8a33d;
        color: #14161d;
        font-weight: 600;
        font-family: 'Space Grotesk', sans-serif;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 1rem;
        font-size: 0.95rem;
        transition: background-color 0.15s ease;
        margin-top: 0.8rem;
    }
    .stButton>button:hover {
        background-color: #f2b458;
        color: #14161d;
    }

    /* ---------- Response console ---------- */
    .response-card {
        background-color: #1a1d24;
        border: 1px solid #2a2d36;
        border-left: 3px solid #4f8cff;
        border-radius: 8px;
        padding: 1.4rem;
        margin-top: 1.6rem;
        line-height: 1.7;
        color: #edeae3;
    }
    .response-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #4f8cff;
        margin-bottom: 0.8rem;
        display: block;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Header ----------
st.markdown("<div class='eyebrow'>gemini-3.5-flash</div>", unsafe_allow_html=True)
st.markdown("<h1 class='title'>Ask Anything</h1>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>A direct line to Gemini. No fluff.</div>",
    unsafe_allow_html=True,
)

# ---------- Input ----------
st.markdown("<div class='field-label'>Query</div>", unsafe_allow_html=True)
input_text = st.text_input(
    "input",
    key="input",
    placeholder="Ask me anything...",
    label_visibility="collapsed",
)

submit = st.button("Ask the question")

# ---------- Response ----------
if submit:
    if input_text.strip() == "":
        st.warning("Type a question first.")
    else:
        with st.spinner("Thinking..."):
            try:
                response = get_gemini_response(input_text)
                st.markdown(
                    f"""<div class='response-card'>
                        <span class='response-label'>◎ Response</span>
                        {response}
                    </div>""",
                    unsafe_allow_html=True,
                )
            except Exception as e:
                st.error(f"Something went wrong: {e}")





# from dotenv import load_dotenv
# load_dotenv()
# import streamlit as st
# import os
# import google.generativeai as genai
# genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


# # function to load gemini pro model and get response
# model =genai.GenerativeModel("gemini-3.5-flash")
# def get_gemini_response(question):
#     response = model.generate_content(question)
#     return response.text

# # initilize our stremlit app 

# st.set_page_config(page_title="Q&A Demo")
# st.header("Gemini LLM Application")
# input=st.text_input("Input :",key="input")
# submit = st.button("Ask the question ")


# # when submit is clicked 
# if submit:
#     response = get_gemini_response(input)
#     st.subheader("The Response is ")
#     st.write(response)




# // second page 
# from dotenv import load_dotenv
# load_dotenv()
# import streamlit as st
# import os
# from PIL import Image
# import google.generativeai as genai

# genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# model =genai.GenerativeModel("gemini-3.5-flash")
# def get_gemini_response(input,image):
#     if input!="":
#         response = model.generate_content([input,image])
#     else:
#         response = model.generate_content([image])
#     return response.text


# st.set_page_config(page_title="Gemini Image Demo")
# st.header("Gemini LLM Application")
# input=st.text_input("Input  prompt:",key="input")

# uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
# image = ""
# if uploaded_file is not None:
#     image = Image.open(uploaded_file)
#     st.image(image, caption="Uploaded Image", use_column_width=True)



# submit = st.button("Tell me about the image :")


# # when submit is clicked
# if submit:
#     response = get_gemini_response(input,image)
#     st.subheader("The Response is ")
#     st.write(response)