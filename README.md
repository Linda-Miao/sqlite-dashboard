# 🗄️ SQLite Database Manager

A user-friendly database management tool built with Python, SQLite, and Streamlit.
Designed for ALL users — from zero technical knowledge to advanced SQL users.

## ✨ Features

- 👥 **View all employees** with one click
- 🏢 **Filter by department** — Engineering, HR, Finance
- 💰 **Sort by salary** highest to lowest
- 📊 **View department budgets** with joined data
- 🤖 **AI Assistant** — describe what you want in plain English
- ⬇️ **Download results** as CSV file
- ⚙️ **Advanced SQL** — type custom queries for tech users

## 🛠️ Built With

- **Python** — main programming language
- **SQLite3** — database engine
- **Streamlit** — web interface
- **OpenRouter AI** — natural language to SQL

## 🚀 How to Run

**1. Clone the repo:**
```bash
git clone https://github.com/Linda-Miao/sqlite-dashboard.git
cd sqlite-dashboard
```

**2. Install dependencies:**
```bash
pip install streamlit pandas
```

**3. Set up database:**
```bash
python3 setup_db.py
```

**4. Add your OpenRouter API key:**
```bash
mkdir -p ~/.streamlit
echo 'OPENROUTER_API_KEY = "your-key-here"' > ~/.streamlit/secrets.toml
```

**5. Run the app:**
```bash
streamlit run app.py
```

## 📸 Screenshots

![Database Manager](screenshot.png)

## 👩‍💻 Author

**Linda Miao**
- GitHub: [@Linda-Miao](https://github.com/Linda-Miao)
- CS & Systems Student @ UW Tacoma
