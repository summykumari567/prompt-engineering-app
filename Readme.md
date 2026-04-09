# 🚀 Prompt Engineering Assistant (AI Powered)

An AI-powered web application that converts simple user inputs into **structured, high-quality prompts** using OpenAI.

---

## 🔥 Why this project?

This project helps you:

* Learn **Prompt Engineering (high-demand skill)**
* Build real-world **AI applications**
* Improve **product thinking + UI design**
* Showcase a **portfolio-ready project**

---

## 💡 Features

* ✅ Convert simple text → structured prompt
* ✅ AI-powered prompt generation
* ✅ Custom inputs:

  * Role (Teacher, Resume Builder, etc.)
  * Format (Bullet, Step-by-step, etc.)
  * Tone (Simple, Professional, Detailed)
* ✅ Prompt history tracking
* ✅ Download generated prompts
* ✅ Clean Streamlit UI

---

## 🧠 How it works

1. User enters a task
2. Selects role, format, tone
3. App sends request to OpenAI
4. AI generates a **well-structured prompt**

---

## 🛠️ Tech Stack

* Python
* Streamlit
* OpenAI API
* python-dotenv

---

## 📂 Project Structure

```
prompt-engineering-app/
│
├── app.py          # Main application
├── .env            # API key (not pushed to GitHub)
├── requirements.txt
└── venv/
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```
git clone https://github.com/summykumari567/prompt-engineering-app.git
cd prompt-engineering-app
```

### 2. Create virtual environment

```
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Add API key

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Run the app

```
streamlit run app.py
```

---

## 💻 Example

### Input:

```
Create a resume for software engineer fresher
```

### Output:

```
Role: Resume Builder
Task: Create a resume for a software engineer fresher
Format: Structured
Constraints:
- Professional tone
- One page
- Highlight skills and projects
```

---

## 📸 Screenshots (optional)

*Add your app screenshots here*

---

## 🚀 Future Improvements

* 🌐 Deploy online (Streamlit Cloud)
* 🔐 User authentication
* 📊 Prompt analytics
* 💾 Save prompts to database

---

## 👩‍💻 Author

**Summy Kumari**
GitHub: https://github.com/summykumari567

---

## ⭐ Contribute

Feel free to fork this repo and improve it!

---

## 📜 License

This project is open-source and available under the MIT License.
