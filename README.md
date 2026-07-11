# 🤖 AI Chat Assistant using Gemini API

## 📌 Project Overview

This project is a Command-Line Interface (CLI) based AI Chat Assistant built using **Python** and the **Google Gemini API**. It allows users to ask questions in natural language and receive intelligent AI-generated responses.

This project was developed as part of the **DStarix Generative AI Internship – Week 1 Assignment**.

---

## 🚀 Features

- Interactive Command-Line Interface (CLI)
- AI-powered responses using Gemini 2.5 Flash
- Secure API key management using `.env`
- Beginner-friendly Python implementation
- Exit command to end the chat
- Simple and clean project structure

---

## 🛠️ Technologies Used

- Python 3.13
- Google Gemini API
- google-genai
- python-dotenv
- Git
- GitHub

---

## 📁 Project Structure

```
week-1-ai-chat-assistant/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
└── venv/
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/ayshasana786/week-1-ai-chat-assistant.git
```

### 2. Navigate to the project folder

```bash
cd week-1-ai-chat-assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a file named `.env` in the project folder.

Example:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

> **Note:** Never upload your `.env` file or API key to GitHub.

---

## ▶️ Run the Application

```bash
python app.py
```

---

## 💻 Example Output

```
==================================================
🤖 AI Chat Assistant
Type 'exit' to quit
==================================================

You: Hello

AI: Hello! How can I help you today?

You: What is Artificial Intelligence?

AI: Artificial Intelligence (AI) is the ability of machines to perform tasks that normally require human intelligence.

You: exit

AI: Goodbye! 👋
```

---

## 📦 Required Packages

Install all required packages using:

```bash
pip install -r requirements.txt
```

---

## 🔒 Security

The following files should **NOT** be uploaded to GitHub:

- `.env`
- `venv/`
- API Keys

Upload `.env.example` instead.

---

## 🔮 Future Improvements

- Web interface using Streamlit
- Chat history
- Conversation memory
- Better error handling
- Support for multiple AI models

---

## 👩‍💻 Author

**Aysha Sana**

M.Sc. Computer Science (Data Analytics)

DStarix Generative AI Internship – Week 1

---

## 📄 License

This project was created for learning purposes as part of the DStarix Generative AI Internship.