import os
import requests
import streamlit as st
from PyPDF2 import PdfReader
from dotenv import load_dotenv

#Load API key
load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

# Page settings
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄"
)

# Title
st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and get AI-powered feedback.")

#Upload PDF
uploaded_file = st.file_uploader(
    "Upload your Resume",
    type=["pdf"]
)

if uploaded_file is not None:

    #Read PDF
    reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    if resume_text.strip() == "":
        st.error("Could not read text from this PDF.")
        st.stop()

    st.success("Resume uploaded successfully!")

    # Show extracted text
    with st.expander("View Resume Text"):
        st.write(resume_text)

    #Analyze button
    if st.button("🔍 Analyze Resume"):

        if not api_key:
            st.error("OpenRouter API key not found.")
            st.stop()

        prompt = f"""
Analyze this resume and give a simple professional review.

Please provide:

1. Resume Score out of 100
2. Skills Found
3. Strengths
4. Areas to Improve
5. Suggestions
6. Suitable Job Roles
7. Recommended Skills to Learn

Keep the answer simple and easy to understand.

Resume:
{resume_text}
"""

        headers = {
            "Authorization": f"Bearer {api_key.strip()}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "openrouter/free",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }

        with st.spinner("Analyzing your resume..."):

            try:

                response = requests.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers=headers,
                    json=data,
                    timeout=60
                )

                if response.status_code == 200:

                    result = response.json()

                    answer = result["choices"][0]["message"]["content"]

                    st.subheader("📊 Resume Analysis")

                    st.write(answer)

                elif response.status_code == 401:

                    st.error(
                        "Invalid OpenRouter API key. "
                        "Please check your .env file."
                    )

                else:

                    st.error(
                        f"OpenRouter error: {response.status_code}"
                    )

            except requests.exceptions.Timeout:

                st.error("Request timed out. Please try again.")

            except requests.exceptions.ConnectionError:

                st.error(
                    "Could not connect to OpenRouter. "
                    "Check your internet connection."
                )

            except Exception as e:

                st.error("Something went wrong.")
                st.write(str(e))


# Footer
st.markdown("---")

st.markdown(
    "<p style='text-align: center;'>"
    "Created by <b>Harikara suthan S</b>"
    "</p>",
    unsafe_allow_html=True
)