'''sales=int(input("enter the sales:"))
if sales>1000:
    print("display the best seller tag")

eligible=input("Eligible Account:")
verified=input("meta verified subscription:")
if eligible=='True' and verified=='True':
    print("verified badge granted")

status=input("is its raining outside:")
if status=="True":
    print("extra charges")

credentials=("admin","admin@123")
uname=input("username:")
pwd=input("password")
if (uname,pwd)==credentials:
    print("login sucessful")
else:
    print("invalid login")

t=('laptop','moblie','watch')
print("Available product:\nlaptop\n mobile \nwatch")
product= input("search product")
if product in t:
    print("found")
else:
    print("not found")

bill= int(input("enter the bill:"))
if bill>99:
    print("you bill is ",bill)
else:
    print("you bill is:",bill+30)'''




