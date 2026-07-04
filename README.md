# 🎓 Study Buddy

### *An AI-Powered Virtual Learning Assistant*

Study Buddy is an intelligent virtual tutor designed to make learning more interactive, personalized, and engaging. Built with **Streamlit** and powered by the **Google Gemini 1.5 Flash API**, it provides students with real-time academic assistance, adaptive explanations, multilingual support, and interactive quizzes—all within a clean chat-based interface.

---

## ✨ Features

* 🤖 **AI-Powered Learning**

  * Get instant answers and detailed explanations across multiple subjects.

* 🌍 **Multilingual Support**

  * Communicate naturally in different languages without losing conversation context.

* 📚 **Personalized Explanations**

  * Receive responses tailored to your level of understanding with clear, step-by-step guidance.

* 📝 **Interactive Mock Quizzes**

  * Test your knowledge through AI-generated questions delivered one at a time.

* 📊 **Automatic Quiz Evaluation**

  * Receive a capability score along with constructive feedback highlighting strengths and areas for improvement.

* 💬 **Context-Aware Conversations**

  * Maintains conversation history to provide more relevant and consistent responses.

* ❤️ **Supportive Learning Experience**

  * Encourages students with positive and motivating responses throughout the learning process.

---

## 🛠️ Tech Stack

| Category                   | Technology                  |
| -------------------------- | --------------------------- |
| **Frontend**               | Streamlit                   |
| **Programming Language**   | Python                      |
| **AI Model**               | Google Gemini 1.5 Flash API |
| **Environment Management** | python-dotenv               |

---

## 📂 Project Structure

```text
Study_Buddy-Chatbot/
│
├── Study_Buddy_Chatbot.py      # Main Streamlit application
├── requirements.txt            # Project dependencies
├── .env                        # Environment variables (not tracked)
├── .gitignore                  # Git ignore rules
├── README.md                   # Project documentation
└── assets/                     # Images and other static resources
```

> *The project structure may vary depending on your repository.*

---

# 🚀 Getting Started

## 1️⃣ Clone the Repository

```bash
git clone <repository-url>
cd Study_Buddy-Chatbot
```

---

## 2️⃣ Create a Virtual Environment *(Recommended)*

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

Install all required packages using:

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt` file, install them manually:

```bash
pip install streamlit google-generativeai python-dotenv
```

---

## 🔑 Configure the API Key

Create a `.env` file in the project root and add your Google Gemini API key.

```env
GEMINI_API_KEY=your_google_gemini_api_key
```

> **Note:** Never upload your `.env` file to GitHub.

---

## ▶️ Run the Application

Launch the Streamlit application using:

```bash
streamlit run Study_Buddy_Chatbot.py
```

The application will automatically open in your default web browser.

---

## 📖 How to Use

1. Start the application.
2. Ask questions on any academic topic.
3. Receive AI-generated explanations and guidance.
4. Take interactive quizzes to assess your understanding.
5. Review your score and feedback to improve your learning.

---

## 📦 Dependencies

* Streamlit
* Google Generative AI
* python-dotenv

Install them using:

```bash
pip install streamlit google-generativeai python-dotenv
```

---

## 📜 License

This project is intended for educational and learning purposes.

---

<div align="center">

### ⭐ If you found this project helpful, consider giving it a star!

**Built with ❤️ using Python, Streamlit, and Google Gemini**

</div>
