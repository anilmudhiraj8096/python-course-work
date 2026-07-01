
'''s='python programming'
for ch  in s:
    print(ch)
    
products=['laptop','mouse','keyboard','charger']
for product in products:
    print(product)
    
names=('sairam','madhav','madhu','bharath','rohit')
for name in names:
    print(name)
    
s={'python','mysql','c','c++','java'}
for i in s:
    print(i)

a={'name':'anil','age':'21'}
for d in a:
    print(d,a[d])

for i in range(2,101,2):
    print(i)
    
for i in range(0,100,):
    print(i)

s='python programming'
for ich in range(len(s)):
    print(ich,s[ich])

cars=['bmw','sokda','lam']
for car in range(len(cars)):
    print (car,cars[car])


s='python programming'
for i in enumerate(s):
    print(i[0],i[1])

    
products=['laptop','mouse','keyboard','charger']
for i in enumerate(products):
    print(i[0],i[1])

d={'pen':'10','book':'50','pencil':'5'}
for a in d :
    print(a,d[a])


for i in range(20):
    if i==15:
        break
    print(i)


for i in range(20):
    if i==15:
        continue
    print(i) 

for i in range (1,11):
    pass'''


pin=1234
for i in range(5):
    epin=int(input("enter the pin:"))
    if pin==epin:
        print("phone is unlock")
        break
    else:
        print("pin is incorrect")

else:
    print("try again after 60 seconds")






































        
    












    
