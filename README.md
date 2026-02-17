<h1 align="center">🔐 Secure HR Attendance AI Assistant</h1>

An enterprise-grade AI-powered HR Attendance Assistant built using:

- LangChain SQL Agent
- Groq LLaMA-4 Maverick 17B
- Supabase PostgreSQL
- SQLAlchemy
- Secure Read-Only Database Access
- Conversation Memory

This system provides secure, controlled, and structured access to employee attendance data (2023–2025).



##  Features

### ✅ Secure Read-Only SQL Access
- Strictly SELECT-only queries
- Prevents INSERT, UPDATE, DELETE, DROP operations
- SQL injection protection

### ✅ Employee Verification
- Always verifies employee existence
- Never exposes other employees’ data
- Enforces access control rules

### ✅ Attendance Analytics
For date range queries:
- Total days
- Present days
- Absent days
- Leave days
- Late days
- Attendance percentage
- Performance rating

### ✅ Performance Rating Logic

- > 90% → Excellent
- 80–90% → Good
- 60–80% → Needs Improvement
- < 60% → Poor

### ✅ Conversation Memory
- Automatically remembers last mentioned employee
- Uses chat history intelligently

### ✅ Enterprise-Level Prompt Engineering
- Structured system prompt
- Input validation
- Strict security constraints
- No hallucination policy

---

## 🏗️ Tech Stack

| Layer | Technology |
|-------|------------|
| LLM | Groq LLaMA-4 Maverick 17B |
| Framework | LangChain |
| Agent | SQL Agent Toolkit |
| Database | Supabase (PostgreSQL) |
| ORM | SQLAlchemy |
| Memory | ConversationBufferMemory |
| Data Generation | Pandas |

---


## ⚙️ Environment Setup

### 1️⃣ Clone Repository

git clone https://github.com/safashafqaat/secure-hr-attendance-ai.git
cd secure-hr-attendance-ai


### 2️⃣ Create Virtual Environment

python -m venv venv
source venv/bin/activate # Windows: venv\Scripts\activate


### 3️⃣ Install Requirements

pip install -r requirements.txt



## 🔐 Environment Variables (.env)

Create a `.env` file:

GROQ_API_KEY=your_groq_key
   
   SUPABASE_URL=your_supabase_url

SUPABASE_KEY=your_supabase_key

SUPABASE_DB_USER=your_db_user

SUPABASE_DB_PASSWORD=your_db_password

SUPABASE_DB_HOST=your_db_host

SUPABASE_DB_PORT=5432

SUPABASE_DB_NAME=postgres


---

## 🗄️ Database Schema

### employees
| Column | Type |
|--------|------|
| employee_id | Integer |
| employee_name | Text |

### attendance
| Column | Type |
|--------|------|
| employee_id | Integer |
| employee_name | Text |
| date | Date |
| status | Text |

---

## 📊 Generate Sample Data

python generate_data.py


Creates:
attendance.csv



## 📥 Insert Data into Supabase

python insert_data.py


- Upserts employees
- Inserts attendance in chunks
- Handles errors gracefully


## 🤖 Run the HR Assistant

python bot.py


Example Queries:

Show attendance for Abdullah Zaman on 2024-05-10

Give me attendance summary for Qais Kambeer from 2024-01-01 to 2024-12-31



## 🔒 Security Design

- Read-only SQL enforcement
- Employee verification before query
- Date validation (2023–2025 only)
- Aggregation-only summaries
- No implicit LIMIT
- Structured professional outputs


## 📈 Real-World Use Case

This project simulates a production-grade enterprise HR AI assistant that:

- Prevents data leakage
- Enforces strict database policies
- Handles structured business logic
- Uses LLM responsibly with guardrails


## 💡 Why This Project is Valuable

This is NOT a simple chatbot.

It demonstrates:

- Secure AI + SQL integration
- LLM guardrail engineering
- Enterprise data access control
- Agent-based architecture
- Production-ready design thinking
