import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Email Automation System", layout="centered")

st.title("📧 Email Automation & Reminder System")

# -----------------------
# MENU
# -----------------------
menu = st.sidebar.selectbox(
    "Choose Action",
    ["Add Contact", "View Contacts", "Send Email"]
)

# -----------------------
# ADD CONTACT
# -----------------------
if menu == "Add Contact":
    st.header("➕ Add New Contact")

    name = st.text_input("Name")
    email = st.text_input("Email")

    if st.button("Add Contact"):
        if name and email:
            try:
                res = requests.post(f"{API_URL}/add-contact", json={
                    "name": name,
                    "email": email
                })

                if res.status_code == 200:
                    st.success("Contact added successfully ✅")
                else:
                    st.error("Failed to add contact ❌")

            except Exception as e:
                st.error(f"Server not running: {e}")
        else:
            st.warning("Please fill all fields")

# -----------------------
# VIEW CONTACTS
# -----------------------
elif menu == "View Contacts":
    st.header("📋 Contact List")

    if st.button("Load Contacts"):
        try:
            res = requests.get(f"{API_URL}/contacts")

            if res.status_code == 200:
                data = res.json()
                st.table(data)
            else:
                st.error("Failed to fetch contacts")

        except Exception as e:
            st.error(f"Error: {e}")

# -----------------------
# SEND EMAIL
# -----------------------
elif menu == "Send Email":
    st.header("📩 Send Email")

    receiver = st.text_input("Receiver Email")
    subject = st.text_input("Subject")
    message = st.text_area("Message")

    if st.button("Send Email"):
        if receiver and subject and message:
            try:
                res = requests.post(f"{API_URL}/send-email", json={
                    "email": receiver,
                    "subject": subject,
                    "message": message
                })

                if res.status_code == 200:
                    st.success("Email sent successfully 🚀")
                else:
                    st.error("Email failed ❌")

            except Exception as e:
                st.error(f"Server not running: {e}")
        else:
            st.warning("Fill all fields")