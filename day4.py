f = open("data.txt", "w")
f.write("Hello Python\nWelcome to File Handling")
f.close()
f = open("data.txt", "r")
print(f.read())
f.close()


f = open("data.txt", "w")
f.write("Hello Python")
f.close()


f = open("data.txt", "a")
f.write("\nWelcome to Python")
f.close()

f = open("data.txt", "a")
f.write("\nWelcome to Python")
f.close()

# f = open("image.jpg", "rb")
# data = f.read()
# print(data)
# f.close()

f = open("data.txt", "r+")
print(f.read())
f.write("\nHello")
f.close()

class customManage:
    def __init__(self, start, stop, step):
        self.current = start
        self.stop = stop
        self.step = step

        if step == 0:
            raise ValueError("step cannot be zero")

    def __iter__(self):
        return self

    def __next__(self):
        if self.step > 0:
            if self.current >= self.stop:
                raise StopIteration
        else:
            if self.current <= self.stop:
                raise StopIteration

        value = self.current
        self.current += self.step

        return value
if __name__ == "__main__":
    # psotive step
    obj = customManage(1, 10, 2)
    for num in obj:
        print(num)

    # negative step
    obj2 = customManage(1,10,-2)

    for num in obj2:
            print(num)



def fibonacci(n):
    a = 0
    b = 1

    for i in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c

n = int(input("Enter the number of terms: "))
fibonacci(n)


# import smtplib
# sender = 'yanamidha1@gmail.com'
# reciever = 'yayushisharma9576@gmail.com'
# password = ''
# message = "yana: you are fired from my company"

# server = smtplib.SMTP('smtp.gmail.com', 587)

# server.starttls()

# server.login(sender, password)

# server.sendmail(sender, reciever, message)

# server.quit()

# print("Email sent successfully!")


import smtplib
import os
from email.message import EmailMessage

sender = os.getenv("yanamidha1@gmail.com")
password = os.getenv("ayushisharma9576")
receiver = "recipient@gmail.com"

message = EmailMessage()
message["Subject"] = "Test Email"
message["From"] = sender
message["To"] = receiver
message.set_content("Hello! This is a test email using Python.")

try:
    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
        server.ehlo()
        server.starttls()
        server.ehlo()

        server.login(sender, password)
        server.send_message(message)

    print("Email sent successfully!")

except Exception as e:
    print("Error:", e)



import smtplib
import ssl
from email.message import EmailMessage

sender_email = "yanamidha1@gmail.com"
receiver_email = "ayushisharma9576@gmail.com"
password = "vcuv zztm soin cxie"

# Create Email
msg = EmailMessage()

msg["Subject"] = "Python SMTP Testing"
msg["From"] = sender_email
msg["To"] = receiver_email

msg.set_content("""
Hello Winners Creek Team,

This is a test email sent using Python SMTP Server.

Regards,
Sandeep
""")

# SMTP Configuration
smtp_server = "smtp.gmail.com"
smtp_port = 465

context = ssl.create_default_context()

# Send Email
try:
    with smtplib.SMTP_SSL(
        smtp_server,
        smtp_port,
        context=context
    ) as server:

        server.login(sender_email, password)

        server.send_message(msg)

    print("Email sent successfully!")

except Exception as e:
    print("Error:", e)    




