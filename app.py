import streamlit as st
import os
from datetime import datetime

st.set_page_config(
    page_title="Think in English Trainer",
    page_icon="💡",
    layout="wide"
)

st.title("💡 Think in English Trainer (Streamlit Version)")
st.markdown("Build your English fluency and train your mind to think directly in English!")

# Google Drive / Local Export Feature Sidebar
st.sidebar.header("📁 Practice Log & Google Drive")
st.sidebar.markdown("You can export your practice logs to Markdown. To sync with Google Drive, save exported files directly into your synced **Google Drive Desktop** folder.")

default_folder = os.path.join(os.path.expanduser("~"), "Desktop")
target_folder = st.sidebar.text_input("Target Folder Path (Google Drive / Local)", value=default_folder)

log_content_input = st.sidebar.text_area("Paste Practice Log (.md content)", placeholder="# Practice Log...", height=150)

if st.sidebar.button("💾 Save to Target Folder"):
    if not log_content_input.strip():
        st.sidebar.warning("Please enter or paste some practice log content first.")
    else:
        try:
            os.makedirs(target_folder, exist_ok=True)
            filename = f"practice_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
            file_path = os.path.join(target_folder, filename)
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(log_content_input)
            st.sidebar.success(f"Successfully saved to:\n`{file_path}`")
        except Exception as e:
            st.sidebar.error(f"Failed to save file: {e}")

st.sidebar.markdown("---")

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

