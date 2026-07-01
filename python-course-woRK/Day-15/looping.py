'''n=int(input("enter the size"))
for row in range(n):
    for col in range(n):
        print('*',end=' ')
    print()

n=int(input("enter the size"))
for row in range(n):
    for col in range(n):
        print(col%2,end=' ')
    print()

n=int(input("enter the size"))
for row in range(n):
    for col in range(n):
        print((row+col)%2 ,end=' ')
    print()

n=int(input("enter the size"))
c=1
for row in range(n):
    for col in range(n):
        print(str(c).zfill(2),end=' ')
        c+=1
    print()

n=int(input("enter the size"))
for row in range(n):
    for col in range(n):
        print((row+col)%2 ,end=' ')
    print()


n=int(input("enter the size"))
for row in range(n):
    for col in range(n):
        print((row+col)%2 ,end=' ')
    print()

n=int(input("enter the size"))
for row in range(n):
    for col in range(n-row):
        print('*' ,end=' ')
    print()

n=int(input("enter the size"))
a=65
for row in range(n):
    for col in range(row+1):
        print(chr(a) ,end=' ')
        a+=1
    print()

n=int(input("enter the size"))
for row in range(n):
    for sp in range(n-row-1):
        print(' ',end=' ')
    for col in range(row+1):     
        print('*',end=' ')
    print()

n=int(input("enter the size"))
for row in range(n):
    for sp in range(row):
        print(' ',end=' ')
    for col in range(n-row):     
        print('*',end=' ')
    print()

n=int(input("enter the size"))
for row in range(n):
    if row<=n:
        
       for col in range(row+1):     
           print('*',end=' ')
    else:
         for col in range(n-row):     
           print('*',end=' ')
    print()'''



























