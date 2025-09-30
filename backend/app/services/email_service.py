import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", 587))
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_RECEIVER = os.getenv("EMAIL_RECEIVER")

def send_email(subject: str, company_name: str, website: str, added_techs: list):
    """Send HTML email with table of detected ERPs."""
    msg = MIMEMultipart()
    msg['From'] = EMAIL_USER
    msg['To'] = EMAIL_RECEIVER
    msg['Subject'] = subject

    # Create HTML table
    table_rows = "".join(f"<tr><td>{company_name}</td><td>{website}</td><td>{tech}</td></tr>" for tech in added_techs)
    html = f"""
    <html>
    <body>
        <h3>New ERP(s) detected for {company_name}</h3>
        <table border="1" cellpadding="5" cellspacing="0">
            <tr>
                <th>Company</th>
                <th>Website</th>
                <th>ERP Technology</th>
            </tr>
            {table_rows}
        </table>
    </body>
    </html>
    """

    msg.attach(MIMEText(html, 'html'))

    try:
        server = smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        print(f"✅ Email sent to {EMAIL_RECEIVER}")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
