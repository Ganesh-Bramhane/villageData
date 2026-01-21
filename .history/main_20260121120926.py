import smtplib
from email.message import EmailMessage
import ssl
import os

SENDER_EMAIL = "ganeshbramhane0700@gmail.com"
APP_PASSWORD = "PASTE_YOUR_16_CHAR_APP_PASSWORD_HERE"

def send_job_email(to_email, company_name):
    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_email
    msg["Subject"] = f"Application for Software / Full Stack Developer – {company_name}"

    body = f"""
Dear Hiring Team,

I hope you are doing well.

I am writing to apply for an entry-level Software / Full-Stack Developer role at {company_name}.
I am an MCA final year student with hands-on experience in Java, Spring Boot, React, and Full-Stack Development through internships and live projects.
I have worked on REST APIs, microservices, CI/CD, and real-world web applications.

I have attached my resume for your review and would be grateful for an opportunity to discuss how I can contribute to your team.

Thank you for your time and consideration.

Best regards,  
Ganesh Bramhane  
Email: {SENDER_EMAIL}
"""

    msg.set_content(body)

    # Attach Resume
    with open("resume.pdf", "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="pdf", filename="Ganesh_Bramhane_Resume.pdf")

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)

    print(f"Email sent to {to_email} for {company_name}")
