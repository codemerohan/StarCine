# 🌟 StarCine AI Summarizer

**StarCine** is a beautifully designed, resume-ready AI application that transforms unstructured paragraphs into highly structured, actionable insights using advanced AI technology.

It takes any input text and returns a professional summary, including a title, a brief paragraph, key takeaways, and sentiment analysis.

## ✨ Features
- **Structured Outputs**: Automatically extracts a Title, Summary, Key Points, and Sentiment.
- **Modern UI**: Built with Streamlit, featuring custom CSS for a gradient, premium feel with responsive layout.
- **Robust AI Integration**: Uses advanced AI models for intelligent text analysis.
- **JSON Mode**: Guarantees perfectly structured data extraction using AI response formatting.

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- An AI API key (obtain from your preferred AI service provider)

### Installation

1. **Clone the repository** (or download the files):
   ```bash
   git clone https://github.com/yourusername/StarCine.git
   cd StarCine
   ```

2. **Set up a virtual environment and install dependencies**:
   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:
   Copy the example environment file:
   ```bash
   # On Windows:
   copy .env.example .env
   # On macOS/Linux:
   cp .env.example .env
   ```
   Open `.env` and add your AI API key.
   Copy the example environment file:
   ```bash
   # On Windows:
   copy .env.example .env
   # On macOS/Linux:
   cp .env.example .env
   ```
   Open `.env` and paste your Mistral API Key inside:
   `MISTRAL_API_KEY=your_key_here`

### Running the App

Start the Streamlit development server:
```bash
streamlit run UIcore.py
```

The application will launch in your default web browser at `http://localhost:8501`.

## 📸 Usage
1. Open the app in your browser.
2. Enter your **Mistral API Key** in the sidebar on the left.
3. Paste a block of text into the main text area.
4. Click **Analyze & Summarize 🚀**.
5. Receive your beautiful, structured JSON-derived output instantly!

## 🛠️ Project Structure
- `core.py`: Contains the core AI logic and API integration.
- `UIcore.py`: The beautiful Streamlit front-end application.
- `requirements.txt`: Python dependencies.

## 🤝 Contributing
Contributions, issues and feature requests are welcome!

## 📝 License
This project is open-source and available under the [MIT License](LICENSE).
