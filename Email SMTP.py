import smtplib 
from email.message import EmailMessage 
import ssl 
import os 
 
def send_email(sender_email, sender_password, receiver_email, subject, body, 
attachment_path=None): 
    # Create the email message object 
    msg = EmailMessage() 
    msg['From'] = sender_email 
    msg['To'] = receiver_email 
    msg['Subject'] = subject 
    msg.set_content(body) 
 
    # Optional: Add file attachment 
    if attachment_path and os.path.exists(attachment_path): 
        with open(attachment_path, 'rb') as f: 
            file_data = f.read() 
            file_name = os.path.basename(attachment_path) 
        msg.add_attachment(file_data, maintype='application', subtype='octet-stream', 
filename=file_name) 
        print(f"   Attached file: {file_name}") 
 
    # Establish a secure connection and send the email 
    try: 
        context = ssl.create_default_context() 
        with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp: 
            smtp.login(sender_email, sender_password) 
            smtp.send_message(msg) 
            print("   Email sent successfully!") 
 
    except smtplib.SMTPAuthenticationError: 
6 
 
        print("  Authentication failed. Please check your email or password.") 
    except Exception as e: 
        print(f"  An error occurred: {e}") 
 
# -------------------------- 
# Example usage 
# -------------------------- 
if __name__ == "__main__": 
    sender_email = input("Enter your email: ") 
    sender_password = input("Enter your app password: ")  # App password for Gmail 
    receiver_email = input("Enter receiver email: ") 
    subject = input("Enter subject: ") 
    body = input("Enter email body: ") 
 
    attach = input("Do you want to attach a file? (y/n): ").lower() 
    attachment_path = None 
    if attach == 'y': 
        attachment_path = input("Enter file path: ") 
 
    send_email(sender_email, sender_password, receiver_email, subject, body, 
attachment_path)