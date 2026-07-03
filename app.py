import streamlit as st
from deep_translator import GoogleTranslator

#  PAGE CONFIG 

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="wide"
)

#   TITLE 
#  SIDEBAR 
st.sidebar.title("⚙️ Settings")

dark_mode = st.sidebar.toggle("🌙 Dark Mode")
if dark_mode:

    st.markdown("""
    <style>

/* =====================
   PREMIUM THEME v3.0
======================== */

html, body, [class*="css"]{
    font-family:'Segoe UI',sans-serif;
}

/* Main Background */

.stApp{
    background:linear-gradient(135deg,#0f172a,#111827,#1e293b);
    color:white;
    animation:fadeIn .8s ease;
}

/* Sidebar */

section[data-testid="stSidebar"]{
    background:linear-gradient(
        180deg,
        #111827,
        #1f2937
    );
    border-right:1px solid rgba(255,255,255,.08);
}

/* Title */

h1{
    text-align:center;
    font-size:48px;
    font-weight:900;
    color:#00E5FF;
    letter-spacing:1px;
    animation:floating 3s infinite;
}

/* Subtitle */

h2,h3,h4,h5,h6,p,label{
    color:white !important;
}

/* Caption */

.stCaption{
    color:#8be9fd !important;
}

/* TextArea */

div[data-testid="stTextArea"] textarea{

    background:rgba(255,255,255,.08)!important;

    color:white!important;

    border-radius:18px;

    border:1px solid rgba(255,255,255,.15);

    backdrop-filter:blur(10px);

    padding:15px;

    transition:.3s;

}

/* Focus */

div[data-testid="stTextArea"] textarea:focus{

    border:2px solid #00E5FF!important;

    box-shadow:0 0 20px rgba(0,229,255,.5);

}

/* Selectbox */

div[data-baseweb="select"]>div{

    background:rgba(255,255,255,.08)!important;

    color:white!important;

    border-radius:15px;

    border:1px solid rgba(255,255,255,.15);

}

/* Buttons */

.stButton>button{

    width:100%;

    height:55px;

    border:none;

    border-radius:15px;

    background:linear-gradient(
        90deg,
        #00C6FF,
        #0072FF
    );

    color:white;

    font-size:18px;

    font-weight:bold;

    transition:.3s;

    box-shadow:0 0 20px rgba(0,198,255,.35);

}

/* Button Hover */

.stButton>button:hover{

    transform:translateY(-2px) scale(1.02);

    box-shadow:0 0 30px rgba(0,198,255,.6);

}

/* Success */

div[data-testid="stAlert"]{

    border-radius:15px;

}

/* Horizontal Line */

hr{

    border:1px solid rgba(255,255,255,.1);

}

/* Scrollbar */

::-webkit-scrollbar{

    width:10px;

}

::-webkit-scrollbar-track{

    background:#111827;

}

::-webkit-scrollbar-thumb{

    background:#00C6FF;

    border-radius:20px;

}

/* Chat/Card Style */

div[data-testid="stVerticalBlock"]{

    border-radius:15px;

}

/* Floating Animation */

@keyframes floating{

0%{

transform:translateY(0);

}

50%{

transform:translateY(-5px);

}

100%{

transform:translateY(0);

}

}

/* Fade */

@keyframes fadeIn{

from{

opacity:0;

transform:translateY(20px);

}

to{

opacity:1;

transform:translateY(0);

}

}

/* Hide Streamlit Menu */

#MainMenu{

visibility:hidden;

}

footer{

visibility:hidden;

}

header{

visibility:hidden;

}

</style>
""", unsafe_allow_html=True)


else:

    st.markdown("""
    <style>

    .stApp{
        background:white;
        color:black;
    }

    </style>
    """, unsafe_allow_html=True)

st.title("🌍 Language Translation Tool")
st.caption("Translate text into multiple languages instantly")

st.markdown("---")

#      LANGUAGE LIST 

languages = {
    "🇺🇸 English":"en",
    "🇧🇩 Bengali":"bn",
    "🇮🇳 Hindi":"hi",
    "🇫🇷 French":"fr",
    "🇩🇪 German":"de",
    "🇪🇸 Spanish":"es",
    "🇯🇵 Japanese":"ja",
    "🇨🇳 Chinese":"zh-CN",
    "🇸🇦 Arabic":"ar",
    "🇷🇺 Russian":"ru"
    }

#          INPUT 

if "input_text" not in st.session_state:
    st.session_state.input_text = ""

if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

text = st.text_area(
    "📝 Enter Text",
    key="input_text",
    height=180,
    placeholder="Type something here..."
)

col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox(
        "📥 From",
        list(languages.keys()),
        index=0
    )

with col2:
    target_lang = st.selectbox(
        "📤 To",
        list(languages.keys()),
        index=1
    )
#        BUTTON 

if st.button("🔄 Translate"):

    if text.strip() == "":
        st.warning("Please enter some text.")

    else:

        with st.spinner("🌍 Translating... Please wait..."):

            translated = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            ).translate(text)
        st.session_state.translated_text = translated

        st.success("✅ Translation Complete")
        st.balloons()
        st.text_area(
            "📄 Translated Text",
            key="translated_text",
            height=180
        )
        st.code(translated)
st.sidebar.markdown("---")

st.sidebar.success("🟢 Translator Online")

st.sidebar.info("""
Developer

Pronay Chakraborty

Version

2.0

Technology

• Python

• Streamlit

• Deep Translator
""")
st.caption(f"📝 Characters : {len(text)}")
st.caption(f"📖 Words : {len(text.split())}")
if st.button("🗑 Clear"):
    st.rerun()
    