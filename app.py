import streamlit as st
import sqlite3
import pandas as pd

# ── page setup ──────────────────────────────────────────
st.set_page_config(page_title="DB Manager", page_icon="🗄️", layout="wide")

# ── colorful custom style ────────────────────────────────
st.markdown("""
<style>
    /* colorful gradient background */
    .stApp {
        background: linear-gradient(135deg, #667eea22, #764ba222, #f093fb22);
    }
    
    /* main title */
    h1 {
        background: linear-gradient(90deg, #667eea, #764ba2, #f093fb);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem !important;
        text-align: center;
    }
    
    /* subtitle */
    .subtitle {
        text-align: center;
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }

    /* big colorful buttons */
    .stButton > button {
        border-radius: 20px !important;
        font-size: 1.1rem !important;
        font-weight: bold !important;
        height: 120px !important;
        border: none !important;
        transition: transform 0.2s !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.15) !important;
    }
    .stButton > button:hover {
        transform: translateY(-4px) !important;
        box-shadow: 0 8px 25px rgba(0,0,0,0.2) !important;
    }

    /* button colors */
    div[data-testid="column"]:nth-child(1) .stButton > button {
        background: linear-gradient(135deg, #667eea, #764ba2) !important;
        color: white !important;
    }
    div[data-testid="column"]:nth-child(2) .stButton > button {
        background: linear-gradient(135deg, #f093fb, #f5576c) !important;
        color: white !important;
    }
    div[data-testid="column"]:nth-child(3) .stButton > button {
        background: linear-gradient(135deg, #4facfe, #00f2fe) !important;
        color: white !important;
    }
    div[data-testid="column"]:nth-child(4) .stButton > button {
        background: linear-gradient(135deg, #43e97b, #38f9d7) !important;
        color: white !important;
    }

    /* result card */
    .result-card {
        background: white;
        border-radius: 20px;
        padding: 20px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        margin-top: 20px;
    }

    /* step headers */
    .step-header {
        background: linear-gradient(90deg, #667eea, #764ba2);
        color: white !important;
        padding: 10px 20px;
        border-radius: 30px;
        display: inline-block;
        font-size: 1.1rem;
        font-weight: bold;
        margin: 15px 0;
    }

    /* success message */
    .stSuccess {
        border-radius: 15px !important;
        font-size: 1.1rem !important;
    }

    /* sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea22, #764ba222) !important;
    }

    /* download button */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #43e97b, #38f9d7) !important;
        color: white !important;
        border-radius: 20px !important;
        border: none !important;
        font-weight: bold !important;
        padding: 10px 20px !important;
    }

    /* department buttons */
    .dept-btn .stButton > button {
        height: 80px !important;
        border-radius: 15px !important;
    }

    /* dataframe */
    .stDataFrame {
        border-radius: 15px !important;
        overflow: hidden !important;
    }

    /* divider */
    hr {
        border: none !important;
        height: 3px !important;
        background: linear-gradient(90deg, #667eea, #f093fb, #43e97b) !important;
        border-radius: 3px !important;
        margin: 20px 0 !important;
    }
</style>
""", unsafe_allow_html=True)

# ── connect to database ──────────────────────────────────
def get_connection():
    return sqlite3.connect("company.db")

def run_query(query):
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    df.columns = [col.replace("_", " ").title() for col in df.columns]
    return df

# ── header ───────────────────────────────────────────────
st.title("🗄️ Database Manager")
st.markdown('<p class="subtitle">✨ Click any button below — no typing needed! ✨</p>',
    unsafe_allow_html=True)
st.markdown("---")

# ── step 1: big colorful buttons ─────────────────────────
st.markdown('<div class="step-header">👇 Step 1: What do you want to see?</div>',
    unsafe_allow_html=True)
st.write("")

col1, col2, col3, col4 = st.columns(4)
with col1:
    btn_all = st.button("👥\n\nSee ALL\nEmployees", use_container_width=True)
with col2:
    btn_dept = st.button("🏢\n\nFind by\nDepartment", use_container_width=True)
with col3:
    btn_salary = st.button("💰\n\nSort by\nSalary", use_container_width=True)
with col4:
    btn_budget = st.button("📊\n\nDepartment\nBudgets", use_container_width=True)

# ── step 2: department picker ────────────────────────────
department = None
if btn_dept:
    st.write("")
    st.markdown('<div class="step-header">👇 Step 2: Pick a department</div>',
        unsafe_allow_html=True)
    st.write("")
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("💻\n\nEngineering", use_container_width=True):
            department = "Engineering"
    with c2:
        if st.button("👔\n\nHR", use_container_width=True):
            department = "HR"
    with c3:
        if st.button("💵\n\nFinance", use_container_width=True):
            department = "Finance"

# ── run query ────────────────────────────────────────────
st.markdown("---")
result = None
result_title = ""

if btn_all:
    result_title = "👥 All Employees"
    result = run_query("SELECT * FROM employees")
elif btn_salary:
    result_title = "💰 Employees by Salary (Highest First)"
    result = run_query("SELECT * FROM employees ORDER BY salary DESC")
elif btn_budget:
    result_title = "📊 Department Budgets"
    result = run_query("""
        SELECT e.name, e.salary, d.budget 
        FROM employees e 
        JOIN departments d ON e.department = d.name
    """)
elif department:
    result_title = f"🏢 {department} Team"
    result = run_query(
        f"SELECT * FROM employees WHERE department = '{department}'"
    )

# ── show results ─────────────────────────────────────────
if result is not None:
    st.markdown(f"### {result_title}")
    st.success(f"✅ Found {len(result)} people!")
    st.dataframe(result, use_container_width=True)
    st.write("")
    csv = result.to_csv(index=False)
    st.download_button(
        label="⬇️ Download Results as CSV",
        data=csv,
        file_name="results.csv",
        mime="text/csv"
    )
# ── AI chat helper ────────────────────────────────────────
st.markdown("---")
st.markdown("### 🤖 Ask AI to help you find data")
st.markdown("*Describe what you want in plain English — AI will write the query for you!*")

user_question = st.text_input(
    "💬 What are you looking for?",
    placeholder="e.g. find Alice's salary and hire date"
)

if st.button("🤖 Ask AI"):
    if user_question.strip() == "":
        st.warning("Please type what you are looking for!")
    else:
        with st.spinner("🤔 AI is thinking..."):
            try:
                import requests
                import json
                api_key = st.secrets["OPENROUTER_API_KEY"]

                response = requests.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers={
                        "Content-Type": "application/json",
                        "Authorization": f"Bearer {api_key}"
                    },
                    json={
                        #"model": "meta-llama/llama-3.2-3b-instruct:free",
                        "model": "google/gemma-3-4b-it:free",
                        "max_tokens": 1000,
                        "messages": [{
                            "role": "user",
                            "content": f"""You are a helpful database assistant.
The database has these tables:

employees (id, name, department, salary, hire_date)
departments (id, name, budget)

The user wants: {user_question}

Rules for SQL query:
- ALWAYS start with SELECT
- ALWAYS include the full query
- NEVER return partial queries like 'WHERE ...' alone
- ALWAYS use complete syntax: SELECT ... FROM ... WHERE ...

Reply in this exact format:
1. One sentence explaining what you understood
2. The complete SQL query (inside a code block)
3. One sentence telling them to copy the query into the Advanced query box below

Keep it very simple — the user may not know SQL."""
                        }]
                    }
                )

                data = response.json()
                ai_reply = data["choices"][0]["message"]["content"]

                # show AI response in a nice box
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, #667eea22, #764ba222);
                    border-left: 4px solid #667eea;
                    border-radius: 15px;
                    padding: 20px;
                    margin: 10px 0;
                ">
                🤖 <strong>AI Assistant says:</strong><br><br>
                {ai_reply.replace(chr(10), '<br>')}
                </div>
                """, unsafe_allow_html=True)

            except Exception as e:
                st.error(f"❌ Error: {e}")
                st.write(f"Response status: {response.status_code}")
                st.write(f"Response body: {response.text}")

# ── advanced hidden section ──────────────────────────────
st.markdown("---")
with st.expander("⚙️ Advanced: Type your own SQL query (for tech users)"):
    query = st.text_area("SQL Query:", value="SELECT * FROM employees", height=100)
    if st.button("▶️ Run Custom Query"):
        try:
            result = run_query(query)
            st.success(f"✅ Found {len(result)} rows!")
            st.dataframe(result, use_container_width=True)
        except Exception as e:
            st.error(f"❌ Something went wrong: {e}")

# ── colorful sidebar ─────────────────────────────────────
st.sidebar.markdown("## 🌈 What's in this database?")
st.sidebar.markdown("---")
st.sidebar.markdown("""
### 👥 Employees
| | Field | Means |
|-|-------|-------|
| 🔢 | ID | Unique number |
| 👤 | Name | Full name |
| 🏢 | Department | Team |
| 💰 | Salary | Pay per year |
| 📅 | Hire Date | Start date |
""")
st.sidebar.markdown("---")
st.sidebar.markdown("""
### 🏢 Departments
| | Field | Means |
|-|-------|-------|
| 🔢 | ID | Unique number |
| 🏢 | Name | Department name |
| 💵 | Budget | Annual budget |
""")
st.sidebar.markdown("---")
st.sidebar.markdown("""
### 💡 Tips
- 👆 Click buttons to search
- ⬇️ Download any result
- ⚙️ Advanced users can type SQL
""")