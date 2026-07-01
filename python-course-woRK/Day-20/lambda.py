from functools import reduce
'''wish= lambda name: f'welcome to the course,{name}'

print(wish('anil'))
print(wish('praveen'))


greater = lambda a,b: a if a>b else b

print(greater(10,3))
print(greater(20,73))
print(greater(45,93))


avg= lambda a,b,c:(a+b+c)/3
print(avg(10,3,30))

gst= lambda p:p+p*0.18
print(gst(1000))
print(gst(800))
print(gst(9000))

l=(1,2,3,4,5)
res1=list(map(lambda i:i*i,l))
print(res1)

s=[12,23,45,56,67,78]
res2=list(filter(lambda i:i%2==0,s))
print(res2)

k=[10,20,30,40]
res3=reduce(lambda sum,i:sum+i,k)
print(res3)

l= {'laptop':5000,'phone':100000,'charger':2000,'mouse':800}
res1=dict(map(lambda i:(i[0],i[1]+i[1]*0.18),l.items()))
print(res1)

def reels():
    l=['1..5','51..100','101..150','151..200','201..250','251..300']
    for i in range(len(l)):
        yield l[i]
r=reels()
while True:
    try:
        print(next(r))
    except StopIteration:
            print('end of reel')
            break

def factors(n):
    return[i for i in range(1,n+1) if n%i==0]

def generators(res):
    for i in res:
        yield i

        
res= factors(30)
f= generators(res)

for i in range(len(res)):
    print(next(f))'''


def fib(n):
    if n==1:
        return [0]
    elif n==2:
        return[0,1]
    elif n>2:
        res=[0,1]
        a,b=0,1
        for i in range(n-2):
            c=a+b
            res.append(c)
            a,b=b,c
            return res
def generaters (re):
    for i in re:
        yield i

re=fib(13)
f=generaters(re)
for i in range(len(re)):
    print(next(f))






        
        
































        






























