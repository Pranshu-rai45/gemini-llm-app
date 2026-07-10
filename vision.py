from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
from PIL import Image
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-3.5-flash")


def get_gemini_response(input_text, image):
    if input_text != "" and image is not None:
        response = model.generate_content([input_text, image])
    elif image is not None:
        response = model.generate_content([image])
    else:
        response = model.generate_content(input_text)
    return response.text


# ---------- Page config ----------
st.set_page_config(page_title="Aperture · Gemini Vision", page_icon="◎", layout="centered")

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
        background-color: #12141a;
        background-image:
            radial-gradient(circle at 15% 10%, rgba(232, 163, 61, 0.05), transparent 40%),
            radial-gradient(circle at 85% 90%, rgba(232, 163, 61, 0.04), transparent 40%);
        max-width: 760px;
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
        font-family: 'Inter', sans-serif;
    }

    .divider {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, #2a2d36, transparent);
        margin: 2rem 0;
    }

    .field-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #8b92a2;
        margin-bottom: 0.5rem;
    }

    .stTextInput>div>div>input {
        background-color: #1a1d24;
        border: 1px solid #2a2d36;
        border-radius: 6px;
        color: #edeae3;
        padding: 0.7rem 0.9rem;
        font-family: 'Inter', sans-serif;
    }
    .stTextInput>div>div>input:focus {
        border-color: #e8a33d;
        box-shadow: 0 0 0 1px #e8a33d;
    }

    [data-testid="stFileUploader"] {
        background-color: #1a1d24;
        border: 1px dashed #3a3d47;
        border-radius: 6px;
        padding: 0.8rem;
    }
    [data-testid="stFileUploader"] section {
        background-color: transparent;
    }
    [data-testid="stFileUploaderDropzoneInstructions"] span {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.8rem;
    }

    .viewfinder {
        position: relative;
        padding: 22px;
        margin: 1.5rem 0;
    }
    .corner {
        position: absolute;
        width: 22px;
        height: 22px;
        border-color: #e8a33d;
    }
    .corner-tl { top: 0; left: 0; border-top: 2px solid #e8a33d; border-left: 2px solid #e8a33d; }
    .corner-tr { top: 0; right: 0; border-top: 2px solid #e8a33d; border-right: 2px solid #e8a33d; }
    .corner-bl { bottom: 0; left: 0; border-bottom: 2px solid #e8a33d; border-left: 2px solid #e8a33d; }
    .corner-br { bottom: 0; right: 0; border-bottom: 2px solid #e8a33d; border-right: 2px solid #e8a33d; }

    .focus-tag {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        color: #e8a33d;
        text-align: center;
        margin-top: 0.6rem;
        letter-spacing: 0.08em;
    }

    .stButton>button {
        width: 100%;
        background-color: #e8a33d;
        color: #12141a;
        font-weight: 600;
        font-family: 'Space Grotesk', sans-serif;
        border: none;
        border-radius: 6px;
        padding: 0.75rem 1rem;
        font-size: 0.95rem;
        transition: background-color 0.15s ease;
        margin-top: 0.5rem;
    }
    .stButton>button:hover {
        background-color: #f2b458;
        color: #12141a;
    }

    .response-card {
        background-color: #1a1d24;
        border: 1px solid #2a2d36;
        border-left: 3px solid #e8a33d;
        border-radius: 6px;
        padding: 1.4rem;
        margin-top: 1.5rem;
        font-family: 'Inter', sans-serif;
        line-height: 1.6;
        color: #edeae3;
    }
    .response-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #e8a33d;
        margin-bottom: 0.8rem;
        display: block;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Header ----------
st.markdown("<div class='eyebrow'>f/1.4 · gemini-3.5-flash</div>", unsafe_allow_html=True)
st.markdown("<h1 class='title'>Aperture</h1>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>Point it at an image. Ask it anything.</div>",
    unsafe_allow_html=True,
)

# ---------- Prompt ----------
st.markdown("<div class='field-label'>Prompt</div>", unsafe_allow_html=True)
input_text = st.text_input(
    "prompt",
    key="input",
    placeholder="What's happening in this frame?",
    label_visibility="collapsed",
)

st.markdown("<div class='field-label'>Subject</div>", unsafe_allow_html=True)
uploaded_file = st.file_uploader(
    "upload", type=["jpg", "jpeg", "png"], label_visibility="collapsed"
)
image = None

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.markdown("<div class='viewfinder'>", unsafe_allow_html=True)
    st.markdown("<span class='corner corner-tl'></span>", unsafe_allow_html=True)
    st.markdown("<span class='corner corner-tr'></span>", unsafe_allow_html=True)
    st.markdown("<span class='corner corner-bl'></span>", unsafe_allow_html=True)
    st.markdown("<span class='corner corner-br'></span>", unsafe_allow_html=True)
    st.image(image, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='focus-tag'>◎ FOCUSED · {uploaded_file.name}</div>", unsafe_allow_html=True)

st.markdown("<hr class='divider'/>", unsafe_allow_html=True)
submit = st.button("Analyze")

# ---------- Response ----------
if submit:
    if image is None and input_text.strip() == "":
        st.warning("Upload an image or enter a prompt first.")
    else:
        with st.spinner("Developing..."):
            try:
                response = get_gemini_response(input_text, image)
                st.markdown(
                    f"""<div class='response-card'>
                        <span class='response-label'>◎ Result</span>
                        {response}
                    </div>""",
                    unsafe_allow_html=True,
                )
            except Exception as e:
                st.error(f"Something went wrong: {e}")