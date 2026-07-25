import smtplib

from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders


def send_email(final_path, filename, category):

    # ---------------- EMAIL CONFIG ----------------

    sender_email = ""
    receiver_email = ""

    # Gmail App Password
    app_password = ""

    # ----------------------------------------------

    msg = MIMEMultipart()

    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = f"{category.title()} Multi-Platform Crawler Report by vinayak bhat"

    body = f"""
Hello,

Please find attached the Multi-Platform Crawler report.

Category : {category}

Platforms:
• Flipkart
• Amazon
• Blinkit
• Zepto
• Instamart

Regards,
Vinayak Bhat
"""

    msg.attach(MIMEText(body, "plain"))

    # Attach CSV
    with open(final_path, "rb") as attachment:

        part = MIMEBase("application", "octet-stream")
        part.set_payload(attachment.read())

    encoders.encode_base64(part)

    part.add_header(
        "Content-Disposition",
        f'attachment; filename="{filename}"'
    )

    msg.attach(part)

    try:

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()

        server.login(sender_email, app_password)

        server.sendmail(
            sender_email,
            receiver_email,
            msg.as_string()
        )

        server.quit()

        print("Email Sent Successfully.")

    except Exception as e:

        print(f"Failed to send email.\nError: {e}")