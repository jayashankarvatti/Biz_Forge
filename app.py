import streamlit as st
import os
import requests
from dotenv import load_dotenv
from groq import Groq
from PIL import Image
import speech_recognition as sr
import io
import urllib.parse


load_dotenv()

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="BizForge AI",
    page_icon="🚀",
    layout="wide"
)

# =========================
# STYLING
# =========================

st.markdown("""
<style>

body {
background: linear-gradient(to right,#1f4037,#99f2c8);
}

.main-title {
font-size:42px;
font-weight:bold;
text-align:center;
color:white;
}

.subtitle {
text-align:center;
color:#eeeeee;
}

.card {
background:white;
padding:20px;
border-radius:10px;
box-shadow:0px 4px 15px rgba(0,0,0,0.2);
margin-bottom:20px;
}

.stButton>button {
background-color:#6C63FF;
color:white;
border-radius:10px;
padding:10px 25px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# TITLE
# =========================

st.markdown("<div class='main-title'>🚀 BizForge AI Branding Suite</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Create your brand identity using Generative AI</div>", unsafe_allow_html=True)

# =========================
# GROQ CLIENT
# =========================

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("MODEL")


# =========================
# GROQ FUNCTION
# =========================

def ask_ai(prompt):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role":"user","content":prompt}]
    )

    return response.choices[0].message.content


# =========================
# LOGO GENERATION FUNCTION
# =========================

def generate_logo(prompt):

    # encode prompt for URL
    encoded_prompt = urllib.parse.quote(prompt)

    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"

    response = requests.get(url)

    if response.status_code != 200:
        print(response.text)
        return None

    return Image.open(io.BytesIO(response.content))


# =========================
# SIDEBAR
# =========================

menu = st.sidebar.radio(
    "AI Branding Tools",
    [
        "🏠 Home",
        "🧠 Brand Generator",
        "🎨 Logo Generator",
        "✍️ Marketing Content",
        "🎯 Design System",
        "📊 Sentiment Analyzer",
        "🤖 Branding Chatbot"
    ]
)

# =========================
# HOME PAGE
# =========================

if menu == "🏠 Home":

    st.markdown("## Welcome to BizForge")

    col1,col2,col3 = st.columns(3)

    with col1:
        st.markdown("### 🧠 Brand Generator")
        st.write("Generate unique startup names instantly")

    with col2:
        st.markdown("### 🎨 Logo Generator")
        st.write("Create AI powered logo concepts")

    with col3:
        st.markdown("### ✍️ Marketing Content")
        st.write("Generate marketing descriptions")

    st.markdown("---")

    st.info("Use the sidebar to access all AI branding tools")

# =========================
# BRAND GENERATOR
# =========================

elif menu == "🧠 Brand Generator":

    st.header("Brand Name Generator")

    industry = st.text_input("Industry")

    keywords = st.text_input("Keywords")

    if st.button("Generate Brand Names"):

        prompt = f"""
        Generate 10 creative brand names.

        Industry: {industry}
        Keywords: {keywords}

        Give short explanation for each.
        """

        result = ask_ai(prompt)

        st.markdown("### Results")
        st.write(result)

        st.download_button(
            "Download Result",
            result,
            "brand_names.txt"
        )

# =========================
# LOGO GENERATOR
# =========================

elif menu == "🎨 Logo Generator":

    st.header("AI Logo Concept Generator")

    brand = st.text_input("Brand Name")
    industry = st.text_input("Industry")
    keywords = st.text_input("Keywords")

    if st.button("Generate Logo Concept"):

        prompt = f"""
        Create a professional logo design concept.

        Brand Name: {brand}
        Industry: {industry}
        Keywords: {keywords}

        Describe:
        - logo style
        - colors
        - shapes
        - typography
        """

        result = ask_ai(prompt)

        st.subheader("Logo Design Concept")
        st.write(result)

        # simple placeholder logo image
        st.image(
            f"https://placehold.co/600x400/111/FFF?text={brand}+Logo",
            caption="Sample Logo Placeholder"
        )

        st.download_button(
            "Download Concept",
            result,
            file_name="logo_concept.txt"
        )

# =========================
# DESIGN SYSTEM
# =========================

elif menu == "🎯 Design System":

    st.header("Brand Color Palette Generator")

    tone = st.selectbox(
        "Brand Tone",
        ["Modern","Playful","Luxury","Minimal"]
    )

    industry = st.text_input("Industry")

    if st.button("Generate Colors"):

        prompt = f"""
        Suggest a color palette.

        Brand tone: {tone}
        Industry: {industry}

        Provide HEX codes and meaning.
        """

        result = ask_ai(prompt)

        st.write(result)

# =========================
# SENTIMENT ANALYSIS
# =========================

elif menu == "📊 Sentiment Analyzer":

    st.header("Customer Review Analyzer")

    review = st.text_area("Paste customer review")

    if st.button("Analyze Sentiment"):

        prompt = f"""
        Analyze sentiment of this review.

        {review}

        Return Positive Neutral or Negative with explanation.
        """

        result = ask_ai(prompt)

        st.write(result)

# =========================
# CHATBOT
# =========================

elif menu == "🤖 Branding Chatbot":

    st.header("AI Branding Assistant")

    if "chat" not in st.session_state:
        st.session_state.chat = []

    question = st.text_input("Ask branding question")

    audio = st.file_uploader(
        "Upload voice question",
        type=["wav"]
    )

    if audio is not None:

        recognizer = sr.Recognizer()

        with sr.AudioFile(audio) as source:

            audio_data = recognizer.record(source)

        text = recognizer.recognize_google(audio_data)

        st.write("Transcribed:", text)

        question = text

    if st.button("Send"):

        answer = ask_ai(question)

        st.session_state.chat.append(("You",question))
        st.session_state.chat.append(("AI",answer))

    for sender,msg in st.session_state.chat:

        st.write(f"**{sender}:** {msg}")

# =========================
# FOOTER
# =========================

st.markdown("---")

st.markdown(
"""
<center>
Built with ❤️ using Streamlit + Groq AI
</center>
""",
unsafe_allow_html=True
)