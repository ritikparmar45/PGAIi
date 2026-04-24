# 🚀 TalentScout: AI Hiring Assistant

**TalentScout** is a next-generation AI recruitment tool designed to automate the initial screening phase of technical hiring. Powered by **Groq's LPU Inference Engine** and **Streamlit**, it provides a lightning-fast, conversational experience that collects candidate data and generates tailored technical interview questions.

---

## 🌟 Key Features

- **⚡ Instant Responses**: Utilizing Groq's `llama-3.3-70b-versatile` for near-zero latency.
- **🛠️ Dynamic Screening**: Automatically generates 3-5 technical interview questions based specifically on the candidate's tech stack.
- **📝 Automated Reporting**: One-click generation of a comprehensive candidate profile report.
- **🛡️ Secure & Private**: Built-in support for environment variables to keep API keys safe.
- **🎨 Premium UI**: A clean, modern chat-based interface with a real-time progress sidebar.

---

## 🛠️ Tech Stack

- **Framework**: [Streamlit](https://streamlit.io/)
- **LLM Engine**: [Groq Cloud](https://console.groq.com/)
- **Language**: Python 3.9+
- **Model**: Llama-3.3-70B

---

## 🚀 Quick Start Guide

Follow these steps to get the Hiring Assistant running on your local machine.

### 1. Prerequisites
Ensure you have **Python 3.9** or higher installed. You will also need a free API key from [Groq](https://console.groq.com/keys).

### 2. Installation
Clone the repository and install the required dependencies:

```bash
# Navigate to the project directory
cd aipg

# Create a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Setup Environment Variables
Create a file named `.env` in the root directory (or rename `.env.template`):

```env
GROQ_API_KEY=your_actual_groq_api_key_here
```

---

## 🎮 Running the Application

Launch the Streamlit dashboard with a single command:

```bash
streamlit run app.py
```

The application will open automatically in your default browser at `http://localhost:8501`.

---

## 📂 Project Structure

```text
aipg/
├── app.py              # Main Application (UI & State)
├── chatbot.py          # AI Logic & Model Integration
├── utils.py            # Input Validation Helpers
├── .env                # Private API Keys (User Created)
├── .gitignore          # Files to exclude from Git
├── requirements.txt    # Project Dependencies
└── README.md           # Documentation
```

---

## 💡 Why use TalentScout?

- **For Recruiters**: Screen 100x more candidates in the same amount of time.
- **For Hiring Managers**: Receive high-quality, pre-screened technical summaries.
- **For Candidates**: Enjoy a fast, responsive, and bias-free initial interaction.

---

## 🤝 Contributing
Contributions are welcome! If you'd like to improve the UI, add new models, or enhance the extraction logic, feel free to fork the repo and submit a PR.

---
Built with ❤️ by **TalentScout Tech**.
