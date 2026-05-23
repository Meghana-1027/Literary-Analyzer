import os
import gradio as gr
from PyPDF2 import PdfReader
from dotenv import load_dotenv
import google.generativeai as genai

# Load the API key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini 1.5 Pro
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-pro-latest")  # Make sure you are using the latest model

# Extract content from uploaded file
def extract_text(file_obj):
    text = ""
    if file_obj.name.endswith(".pdf"):
        pdf = PdfReader(file_obj)
        for page in pdf.pages:
            text += page.extract_text() or ""
    elif file_obj.name.endswith(".txt"):
        text = file_obj.read().decode("utf-8")
    return text.strip()

# Prompt template builder
def build_prompt(text):
    return f"""
You are an expert in literary analysis. Analyze the following text (poem, song, or literature passage):
{text}

Follow this structure:
1. **Introduction**:
   - Hook
   - Context (author/work/genre, inferred if needed)
   - Thesis Statement

2. **Body Paragraphs**:
   - Topic Sentence (linked to thesis)
   - Evidence (quotes/paraphrases)
   - Analysis
   - Literary Elements: plot, setting, characters, theme, symbolism, figurative language

3. **Poetic Devices Analysis**:
   - Identify and explain the use of poetic devices in the text.
   - Common devices to identify: simile, metaphor, personification, alliteration, imagery, hyperbole, onomatopoeia, enjambment, assonance, consonance, etc.
   - For each device:
     - Mention the line or phrase where it is used.
     - Explain how and why it is used.
     - Discuss its effect on the reader or the meaning of the text.

4. **Conclusion**:
   - Restate the thesis in different words
   - Summarize the key analytical points
   - End with a compelling insight or observation

**Important**: Be interpretive, not descriptive. Use refined academic tone. Avoid summarizing the plot. Provide deep analysis with examples.
"""

# Main function
def analyze(text, file):
    if not text and file is None:
        return "Please enter text or upload a file."

    content = text
    if file:
        content = extract_text(file)

    if not content.strip():
        return "The uploaded file has no readable content."

    prompt = build_prompt(content)
    response = model.generate_content(prompt)
    return response.text

# Gradio UI
iface = gr.Interface(
    fn=analyze,
    inputs=[
        gr.Textbox(label="Enter Text (or leave empty if uploading a file)", lines=10),
        gr.File(label="Upload a .pdf or .txt file (optional)")
    ],
    outputs=gr.Textbox(label="Literary Analysis", lines=30),
    title="Literary Analyzer",
    description="Upload or paste a literary piece (poem/song/text) to generate a complete literary analysis, including poetic devices used."
)

if __name__ == "__main__":
    iface.launch()
