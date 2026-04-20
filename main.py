import os
import threading
import time
import smtplib, ssl
from dotenv import load_dotenv


load_dotenv()

def sendmessage(n):
    port = 465  # For SSL
    smtp_server = "smtp.gmail.com"
    sender_email = os.getenv("SENDER_EMAIL")
    receiver_email = os.getenv("RECEIVER_EMAIL")
    password = os.getenv("PASSWORD")
    message = """\
    Subject: Hi there

    This message is sent from Python."""

    # context = ssl.create_default_context()
    with smtplib.SMTP_SSL(smtp_server, port) as server:
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, message)



# # mail = ["akmalxonovazizxon5@gmail.com", "mr.abdulloh3345@gmail.com", "boburbaxtiyorov338@gmail.com", "ibodatoktamova@gmail.com", "abdurahmonovhasanboy0708@gmail.com", "darkside2007darkside@gmail.com", "darkside2007darkside@gmail.com", "madinne3@gmail.com", "bobirjonmuxammadov20314@gmail.com", "iskandarjon220710@gmail.com", "abuzafareshboboyev1@gmail.com", "elgbekinogamov2010@gmail.com", "azizbekisomiddinov52@gmail.com", "u.gayratov0704@gmail.com", "musurmonovsalohiddin0@gmail.com", "isamatovismail@gmail.com", "yodgoreshboriyev14@gmail.com", "behruzbahromov007@gmail.com", "jayhunidrisov@gmail.com", "muhammadjumayev02@gmail.com", "abdurahmonulashov2011@gmail.com", "dasilbek461@gmail.com"]
# mail = ["madinne3@gmail.com", "dinaz.offi@gmail.com", "ibodatoktamova@gmail.com"]

print("\nOddiy:\n")
start = time.time()
for n in mail:
    sendmessage(n)
end = time.time()

print("Messages sent!")
print(end - start)

#
# print("\nThreading:\n")
#
# threads = []
# start1 = time.time()
#
# for i in mail:
#     p = threading.Thread(target=sendmessage, args=(i,))
#     threads.append(p)
#     p.start()
#
# for p in threads:
#     p.join()
#
# end1 = time.time()
#
# print("Messages sent!")
# print(end1 - start1)

