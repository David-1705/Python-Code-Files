city = input("what is the name of youe city")
temp = float(input("what is the temperature in celcius"))
if temp>40:
    print("warning hot")

if temp>25:
    print("Great day go outside")

else:
    print("Grab a Jacket before you go out")

if temp>35:
    print("scorching hot")
elif temp>25:
    print("warm and sunny")
elif temp>15:
    print("cool and breezy")
else:
    print("cold")
import datetime
import calendar
dd= datetime.datetime.now()
cc= calendar.calendar(dd.year)
print(cc)
