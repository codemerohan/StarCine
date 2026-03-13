# 🌟 StarCine AI Summarizer

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)
![License](https://img.shields.io/badge/License-MIT-green)

**StarCine AI Summarizer** is a beautifully designed, resume-ready AI application that transforms unstructured paragraphs into highly structured, actionable insights using advanced AI technology.

It takes any input text and returns a professional summary including a **title, a brief paragraph, key takeaways, and sentiment analysis**.

---

# ✨ Features

- **Structured Outputs** – Automatically extracts a **Title, Summary, Key Points, and Sentiment** from raw text.
- **Modern UI** – Built with **Streamlit**, featuring custom CSS with a gradient premium interface and responsive layout.
- **Robust AI Integration** – Uses **Mistral AI models** for intelligent text understanding and summarization.
- **JSON Mode** – Ensures perfectly structured responses using AI JSON formatting.
- **Simple & Fast Workflow** – Paste text and instantly generate structured insights.

---

# 🎬 Demo

A simple AI-powered interface that converts raw text into structured insights in seconds.

Built using **Streamlit + Mistral AI API**.

Example Output:

```
Title: AI in Healthcare

Summary:
Artificial intelligence is transforming healthcare by improving diagnostics, treatment planning, and patient care.

Key Points:
- AI assists doctors in medical imaging.
- Machine learning predicts disease risk.
- Automation reduces administrative workload.

Sentiment: Positive
```

---

# 🧰 Tech Stack

- **Python**
- **Streamlit**
- **Mistral AI API**
- **JSON Structured Outputs**
- **Python-dotenv**
- **Custom CSS UI**

---

# 🚀 Getting Started

## Prerequisites

- Python **3.10+**
- An **AI API key** (Mistral AI)

---

## Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/StarCine.git
cd StarCine
```

---

### 2️⃣ Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows**

```bash
.venv\Scripts\activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure environment variables

Copy the example environment file:

**Windows**

```bash
copy .env.example .env
```

**macOS / Linux**

```bash
cp .env.example .env
```

Open `.env` and paste your **Mistral API Key**:

```
MISTRAL_API_KEY=your_key_here
```

---

# ▶️ Running the App

Start the Streamlit development server:

```bash
streamlit run UIcore.py
```

The application will open automatically in your browser:

```
http://localhost:8501
```

---

# 📸 Usage

1. Open the application in your browser.
2. Enter your **Mistral API Key** in the sidebar.
3. Paste a block of text into the input box.
4. Click **Analyze & Summarize 🚀**.
5. Receive your **structured AI-generated insights instantly**.

---

# 🛠️ Project Structure

```
StarCine/
│
├── core.py            # Core AI logic and API integration
├── UIcore.py          # Streamlit frontend application
├── requirements.txt   # Project dependencies
├── .env.example       # Example environment configuration
└── README.md
```

---

# 💡 Why This Project?

This project demonstrates key **AI engineering and development skills**:

- LLM API integration
- Prompt engineering
- Structured AI outputs
- Streamlit UI development
- Environment variable management
- Clean project structure

It serves as a **resume-ready GenAI project** showcasing practical AI application development.

---

# 🚀 Future Improvements

- 🔍 **Multi-Document Summarization** – Allow users to summarize multiple texts simultaneously.
- 📄 **File Upload Support** – Upload and summarize **PDF, DOCX, and TXT** files.
- 🌐 **Multi-Language Support** – Support summarization in multiple languages.
- 🧠 **Advanced Sentiment Analysis** – Detect nuanced emotional tones beyond simple categories.
- 📊 **Visualization Dashboard** – Add charts for sentiment and key insights.
- 🗂 **History & Export Feature** – Save past analyses and export results as **JSON or PDF**.
- 🤖 **Multi-Model Support** – Let users choose between **Mistral, Gemini, OpenAI, etc.**
- ⚡ **FastAPI Backend** – Convert the application into a REST API for integration with other systems.
- ☁️ **Cloud Deployment** – Deploy using **AWS, Docker, or Streamlit Cloud**.
- 🔐 **User Authentication** – Add login and API key management for secure usage.

---


# 📝 License

This project is open-source and available under the **MIT License**.
