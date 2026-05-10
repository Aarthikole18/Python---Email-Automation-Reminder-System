# 📧 Email Automation & Reminder System

## 🚀 Overview
A Python-based system that automates email sending and scheduled reminders using SMTP, FastAPI, and Streamlit. It simulates real-world workflows like alerts, follow-ups, and notifications.

---

## 🎯 Features
- Add and manage contacts (CSV)
- Send automated emails via SMTP
- Schedule reminders
- FastAPI backend APIs
- Streamlit UI dashboard
- Email status tracking

---

## 🛠 Tech Stack
- Python  
- FastAPI  
- Streamlit  
- Pandas  
- SMTP  
- CSV  
- Uvicorn  

---

## 📁 Project Structure
```
src/ → Backend logic (API, email, scheduler)  
data/ → Contact CSV file  
app_streamlit.py → UI dashboard  
```

---

## ⚙️ Setup

```bash
git clone <repo-link>
cd email-automation-system
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

## 🚀 Run Project

### Start API
```bash
uvicorn src.api:app --reload
```

### Run Email System
```bash
python src/main.py
```

### Run Streamlit UI
```bash
streamlit run app_streamlit.py
```

---

## 📸 Screenshots

### 🔹 Streamlit Dashboard
![Streamlit Dashboard](images/streamlit_dashboard.png)

---

### 🔹 Add Contact API Response
![Add Contact](images/api_add_contact.png)

---

### 🔹 Email Sent Logs
![Email Logs](images/email_sent_output.png)

---

### 🔹 CSV Contact Database
![CSV Data](images/contacts_csv.png)
---

## 📌 Author
Aarthi Kole

---

## ⭐ Note
This project demonstrates real-world email automation, scheduling, and backend API integration using Python.