# Literary Analyzer

An AI-powered literary analysis application that generates detailed academic-style interpretations of poems, songs, and literary passages using Google Gemini 1.5 Pro.

The application allows users to either:

* paste text directly,
* or upload `.pdf` and `.txt` files

to receive a structured literary analysis with poetic device identification and interpretive commentary.

---

## Features

* AI-powered literary analysis using Gemini 1.5 Pro
* Upload PDF or TXT literary documents
* Automatic text extraction from PDFs
* Academic-style literary critique generation
* Poetic device identification and explanation
* Interactive Gradio web interface
* Real-time AI response generation

---

## Tech Stack

* Python
* Gradio
* Google Gemini 1.5 Pro API
* PyPDF2
* dotenv

---

## Project Workflow

1. User uploads a literary document or pastes text.
2. Text is extracted and processed.
3. A structured literary analysis prompt is generated.
4. Gemini 1.5 Pro analyzes the content.
5. The application displays:

   * introduction,
   * thematic analysis,
   * literary elements,
   * poetic devices,
   * interpretive conclusion.

---

## Supported File Formats

* `.pdf`
* `.txt`

---

## Prompt Engineering Structure

The model generates analysis using the following structure:

### 1. Introduction

* Hook
* Context
* Thesis statement

### 2. Body Paragraphs

* Topic sentence
* Evidence
* Analysis
* Literary elements

### 3. Poetic Devices Analysis

Identifies:

* Simile
* Metaphor
* Personification
* Imagery
* Alliteration
* Hyperbole
* Assonance
* Consonance
* Enjambment
* Symbolism
* And more

### 4. Conclusion

* Thesis restatement
* Summary of analysis
* Final interpretive insight

---

## Installation

### Clone the repository

```bash
git clone YOUR_GITHUB_LINK
cd Literary-Analyzer
```

---

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Get your API key from:

[Google AI Studio](https://aistudio.google.com/?utm_source=chatgpt.com)

---

## Run the Application

```bash
python app.py
```

The Gradio interface will launch locally in your browser.

---

## Example Use Cases

* Literary research
* Academic essay preparation
* Poetry interpretation
* Song lyric analysis
* Classroom learning
* Thematic exploration

---

## Sample Output

The application generates:

* thematic interpretation,
* poetic device explanations,
* textual evidence,
* academic literary commentary,
* deep interpretive insights.

---

## User Interface

The Gradio interface includes:

* text input field,
* file upload option,
* generated literary analysis output section.

---

## Future Improvements

* Support for DOCX files
* Multi-language literary analysis
* Tone customization
* Citation generation
* Downloadable analysis reports
* Comparative literary analysis

---

## Project Highlights

* Combines Generative AI with literary studies
* Uses prompt engineering for structured academic outputs
* Integrates file parsing with real-time LLM analysis
* Designed for students, researchers, and literature enthusiasts

---

## Author

Meghana Tanikella
Department of Computer Science and Engineering
Sathyabama Institute of Science and Technology

---

## License

This project is intended for educational and research purposes.
