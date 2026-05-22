import os
import ssl
import smtplib
import datetime as dt
from email.message import EmailMessage
from email.utils import make_msgid, formatdate


now = dt.datetime.now()

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587

my_email = os.environ.get("email")
my_password = os.environ.get("password")

message = EmailMessage()

message["Subject"] = "Hello World!"
message["From"] = my_email
message["To"] = "recipient@gmail.com"
message["Cc"] = "recipient_2@outlook.com"
message["Date"] = formatdate(localtime=True)

message["Message-ID"] = make_msgid()
message["X-Mailer"] = "Python smtplib"

text = f"How many wood would a woodchuck chuck, if a woodchuck could chuck wood"
html_text = f"""
<html>
  <body>
    <h2>Good Evening</h2>
    <p>How many wood would a woodchuck chuck, if a woodchuck could chuck wood.</p>
    <footer>{now.strftime("%e/%m/%Y %H:%M")}</footer>
  </body>
</html>
"""

message.set_content(text)
message.add_alternative(html_text, subtype="html")

attachment_path = "example.pdf"
if os.path.exists(attachment_path):
    with open(attachment_path, "rb") as f:
        file_data = f.read()
        file_name = os.path.basename(attachment_path)

    message.add_attachment(
        file_data,
        maintype="application",
        subtype="pdf",
        filename=file_name
    )

context = ssl.create_default_context()


try:
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=25) as connection:
        connection.ehlo()
        connection.starttls(context=context)
        connection.login(user=my_email, password=my_password)
        connection.send_message(message, from_addr=my_email, to_addrs=message["To"], mail_options="SMTPUTF8")
    print("Successfully sent.")
except smtplib.SMTPAuthenticationError:
    print("Authentication failed.")

except smtplib.SMTPConnectError:
    print("Connection failed.")

except smtplib.SMTPRecipientsRefused:
    print("Recipient refused.")

except smtplib.SMTPException as e:
    print(f"SMTP error: {e}")

except Exception as e:
    print(f"Unexpected error: {e}")

