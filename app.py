import streamlit as st
import os

st.set_page_config(
    page_title="Think in English Trainer",
    page_icon="💡",
    layout="wide"
)

st.title("💡 Think in English Trainer (Streamlit Version)")
st.markdown("Build your English fluency and train your mind to think directly in English!")

# Path to the HTML file
html_path = os.path.join(os.path.dirname(__file__), "index.html")

if os.path.exists(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    
    # Render the HTML/JS application inside Streamlit via components.html
    import streamlit.components.v1 as components
    components.html(html_content, height=850, scrolling=True)
else:
    st.error("Could not find index.html in the project directory!")
