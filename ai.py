import streamlit as st
import PyPDF2
from openai import OpenAI

# Initialize the OpenAI client
client = OpenAI(api_key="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")


# Streamlit page setup
st.set_page_config(page_title="AI MCQ Generator", page_icon="🧠", layout="centered")

# Custom CSS for a modern UI look
st.markdown("""
    <style>
        .main {
            background-color: #f5f7fa;
            padding: 2rem;
            border-radius: 10px;
        }
        .stButton>button {
            background-color: #4CAF50;
            color: white;
            border: none;
            padding: 10px 24px;
            text-align: center;
            border-radius: 8px;
            font-size: 16px;
        }
        .stButton>button:hover {
            background-color: #45a049;
        }
    </style>
""", unsafe_allow_html=True)

# Title and description
st.title("🧠 AI-Powered MCQ Generator")
st.markdown("Upload a **PDF document**, and let AI generate **multiple-choice questions** based on its content!")

# Upload section
uploaded_file = st.file_uploader("📄 Upload your PDF file", type=["pdf"])

def extract_text_from_pdf(pdf_file):
    """Extract text from an uploaded PDF file."""
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

if uploaded_file is not None:
    st.success("✅ PDF uploaded successfully!")

    # Extract text
    with st.spinner("📖 Extracting text from PDF..."):
        text_data = extract_text_from_pdf(uploaded_file)

    st.write(f"**Extracted Text Length:** {len(text_data)} characters")

    if len(text_data) < 200:
        st.warning("⚠️ The PDF seems too short. Please upload a longer document.")
    else:
        if st.button("✨ Generate MCQs"):
            with st.spinner("🤖 Generating MCQs... please wait"):
                # Send request to OpenAI API
                prompt = f"""
                You are an AI that generates educational multiple-choice questions.
                Read the following text and create 5 clear, relevant MCQs with 4 options each.
                Indicate the correct answer for each question.

                Text:
                {text_data[:4000]}  # Limit text to avoid exceeding token limit
                """

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": "You are a helpful AI quiz generator."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7,
                )

                mcqs = response.choices[0].message.content
                st.subheader("🎯 Generated MCQs")
                st.markdown(mcqs)

                st.download_button(
                    label="💾 Download MCQs as Text",
                    data=mcqs,
                    file_name="generated_mcqs.txt",
                    mime="text/plain"
                )

else:
    st.info("👆 Please upload a PDF file to get started.")
