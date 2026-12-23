import pywhatkit

phone_no=input("Enter recipient's phone numer(+94XXXXXXXXX): ")
msg=input("Enter the message: ")

hour=int(input("Enter the hour(24 hour format): "))
min=int(input("Enter the minute: "))

pywhatkit.sendwhatmsg(phone_no,msg, hour, min)