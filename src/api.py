from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from src.mailer import send_email

app = FastAPI()

CONTACT_FILE = "data/contacts.csv"

# -----------------------
# MODEL
# -----------------------
class Contact(BaseModel):
    name: str
    email: str

class EmailRequest(BaseModel):
    email: str
    subject: str
    message: str

# -----------------------
# ADD CONTACT
# -----------------------
@app.post("/add-contact")
def add_contact(contact: Contact):
    df = pd.read_csv(CONTACT_FILE)

    new_row = pd.DataFrame([{
        "name": contact.name,
        "email": contact.email
    }])

    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(CONTACT_FILE, index=False)

    return {"message": "Contact added"}

# -----------------------
# GET CONTACTS
# -----------------------
@app.get("/contacts")
def get_contacts():
    df = pd.read_csv(CONTACT_FILE)
    return df.to_dict(orient="records")

# -----------------------
# SEND EMAIL
# -----------------------
@app.post("/send-email")
def send_mail(req: EmailRequest):
    status = send_email(req.email, req.subject, req.message)
    return {"status": status}