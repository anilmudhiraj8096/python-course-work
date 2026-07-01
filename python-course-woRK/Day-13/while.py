'''i=1
while i<=10:
    print(i)
    i+=1
    
i=30
while i<=50:
     print(i)
     i+=2

i=10
while i>=1:
    print(i)
    i-=1

j=29
while j>=1:
    print(j)
    j-=2

s=(1,23,45,6,12,24,24,43)
i=0
while i<(len(s)):
      print(i,s[i])
      i+=1

i=0
while i<=10:
    i+=1
    if i==5:
        continue
    print(i)


i=0
while i<=10:
    i+=1
    pass
    
x=10
y=10
z=None

assert x!=None and y!=None and z!=None, "check the variabes that you assgin"
print(x,y,z)

api=""
assert api !="","update the api" 

l=[]
while True:
    product=input("enter the product:")
    price=float(input("enter the price:"))
    quantity=int(input("enter the quantity:"))
    l.append([product,price,quantity])
    status=input("[D]one or [N]ext:").upper()
    if status=='D':
        bill=0
        for i in l:
            print(f'{i[0]}:{i[1]}*{i[2]}={i[1]*i[2]}')
            bill+=i[1]*i[2]
        print(f'Total Bill:${bill}')
        print('Thanks for shopping!!1!')
        break

number=5
while True:
    n=int(input("guess the number:"))
    if number==n:
        print("your guess is correct!!!")
        break
    else:
        print("incorrect,try again")'''

l=[9,0,0,6,0,5,0,2,45,87,12,4,90,23,0,0,0,0,0,3,5]
while 0 in l:
    l.remove(0)
print(l)

        































        






































































































































































































































































































































