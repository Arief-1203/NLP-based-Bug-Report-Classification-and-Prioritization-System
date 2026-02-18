
import streamlit as st
import requests
import json

# Backend API URL
API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(
    page_title="Bug Report Classifier",
    page_icon="🐞",
    layout="centered"
)

st.title("🐞 Bug Report Classifier & Prioritizer")
st.markdown("""
<style>
    .reportview-container {
        background: #f0f2f6;
    }
    .main {
        background-color: #ffffff;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
</style>
""", unsafe_allow_html=True)

st.write("Enter the bug details below to automatically classify its category and priority.")

with st.form("bug_form"):
    title = st.text_input("Bug Title", placeholder="e.g., Login button not working on homepage")
    description = st.text_area("Description", placeholder="Describe the issue in detail...", height=150)
    
    submitted = st.form_submit_button("Analyze Bug Report")

if submitted:
    if title and description:
        with st.spinner("Analyzing..."):
            try:
                payload = {"title": title, "description": description}
                response = requests.post(API_URL, json=payload)
                
                if response.status_code == 200:
                    result = response.json()
                    category = result.get("category", "Unknown")
                    priority = result.get("priority", "Unknown")
                    
                    st.success("Analysis Complete!")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.metric(label="Predicted Category", value=category)
                    
                    with col2:
                        # Color code priority
                        priority_color = "normal"
                        if priority == "Critical":
                            priority_color = "off" # Streamlit metric delta_color doesn't support custom colors easily, using inverse for effect or just text
                        
                        st.metric(label="Predicted Priority", value=priority)
                        
                    if priority == "Critical":
                         st.error("⚠️ This is a Critical issue! Immediate attention required.")
                    elif priority == "High":
                         st.warning("🔥 High priority issue.")
                    elif priority == "Medium":
                         st.info("ℹ️ Medium priority.")
                    else:
                         st.success("✅ Low priority.")
                        
                else:
                    st.error(f"Error: {response.status_code} - {response.text}")
            except requests.exceptions.ConnectionError:
                st.error("Error: Could not connect to the backend API. Is it running?")
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")
    else:
        st.warning("Please fill in both the title and description.")

st.markdown("---")
st.caption("Powered by NLP & Scikit-Learn | Built with FastAPI & Streamlit")
