import streamlit as st
import os
import json
from datetime import datetime
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload
import io

st.set_page_config(
    page_title="Think in English Trainer",
    page_icon="💡",
    layout="wide"
)

st.title("💡 Think in English Trainer (Streamlit Version)")
st.markdown("Build your English fluency and train your mind to think directly in English!")

# Google Drive Cloud Sync via Streamlit Secrets
st.sidebar.header("☁️ Google Drive Cloud Sync")
st.sidebar.markdown("Sync your practice logs and progress directly to your Google Drive `progress.json` file using Google Cloud API & Streamlit Secrets.")

# Helper function to get Google Drive API service
@st.cache_resource
def get_drive_service():
    try:
        if "gcp_service_account" in st.secrets:
            service_account_info = dict(st.secrets["gcp_service_account"])
            credentials = service_account.Credentials.from_service_account_info(
                service_account_info,
                scopes=["https://www.googleapis.com/auth/drive.file"]
            )
            return build('drive', 'v3', credentials=credentials)
    except Exception as e:
        st.sidebar.error(f"Failed to authenticate Google Drive API: {e}")
    return None

drive_service = get_drive_service()
file_id = st.secrets.get("gdrive_file_id", "") if "gdrive_file_id" in st.secrets else ""

if not file_id:
    st.sidebar.warning("⚠️ `gdrive_file_id` is missing in Streamlit secrets.")

log_content_input = st.sidebar.text_area("Paste Practice Log (.md content)", placeholder="# Practice Log...", height=150)

col1, col2 = st.sidebar.columns(2)

if col1.button("☁️ Sync to Google Drive"):
    if not drive_service or not file_id:
        st.sidebar.error("Google Drive API or File ID not properly configured in Streamlit secrets.")
    elif not log_content_input.strip():
        st.sidebar.warning("Please enter or paste some practice log content first.")
    else:
        try:
            # Read existing progress.json or create new structure
            request = drive_service.files().get_media(fileId=file_id)
            existing_data = {}
            try:
                content_stream = io.BytesIO(request.execute())
                existing_data = json.load(content_stream)
            except Exception:
                existing_data = {"logs": []}

            if "logs" not in existing_data:
                existing_data["logs"] = []

            # Append new log entry
            new_entry = {
                "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "content": log_content_input
            }
            existing_data["logs"].append(new_entry)

            # Upload updated JSON back to Google Drive
            updated_content = json.dumps(existing_data, indent=2, ensure_ascii=False)
            media = MediaIoBaseUpload(io.BytesIO(updated_content.encode('utf-8')), mimetype='application/json', resumable=True)
            
            drive_service.files().update(
                fileId=file_id,
                media_body=media
            ).execute()

            st.sidebar.success("Successfully synced practice log to Google Drive `progress.json`!")
        except Exception as e:
            st.sidebar.error(f"Google Drive sync failed: {e}")

if col2.button("📥 Load from Google Drive"):
    if not drive_service or not file_id:
        st.sidebar.error("Google Drive API or File ID not properly configured in Streamlit secrets.")
    else:
        try:
            request = drive_service.files().get_media(fileId=file_id)
            content_stream = io.BytesIO(request.execute())
            data = json.load(content_stream)
            st.sidebar.success("Successfully loaded progress data from Google Drive!")
            st.sidebar.json(data)
        except Exception as e:
            st.sidebar.error(f"Failed to load from Google Drive: {e}")

st.sidebar.markdown("---")

# Path to the HTML file
html_path = os.path.join(os.path.dirname(__file__), "index.html")

if os.path.exists(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    
    # Render with a generous height (e.g. 3500px) so the browser uses the main outer scrollbar smoothly
    import streamlit.components.v1 as components
    components.html(html_content, height=3500, scrolling=False)
else:
    st.error("Could not find index.html in the project directory!")


