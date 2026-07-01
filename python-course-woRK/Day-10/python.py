Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
s=set()
s={1,2,3,4,5,5}
s
{1, 2, 3, 4, 5}
s={0,9,8,6,12,34,4}
s
{0, 34, 4, 6, 8, 9, 12}
34 in s
True
8 in s
True
20 not in s
True
s=set
s=set()
s.add(1)
s.add("bharath ane nenu")
s.add(10.3)
s.add(5+3j)
s.add((1,2,3))
s.add(False)
s
{False, 1, 10.3, (1, 2, 3), (5+3j), 'bharath ane nenu'}
{False, 1, 10.3, (1, 2, 3), (5+3j), 'bharath ane nenu'}
{False, 1, 'bharath ane nenu', 10.3, (1, 2, 3), (5+3j)}
girls={'kavitha','anuhya','chandini','alekhya','sarayu'}
boys={'sairam','madhav' vamsi}
SyntaxError: invalid syntax. Perhaps you forgot a comma?
boys={'sairam','madhav' 'vamshi' 'bharath'}
girl|boys
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    girl|boys
NameError: name 'girl' is not defined. Did you mean: 'girls'?
girls|boys
{'chandini', 'sarayu', 'alekhya', 'sairam', 'kavitha', 'madhavvamshibharath', 'anuhya'}
girls&boys
set()
topper={'sairam','madhav'}
topper&boys
{'sairam'}
boys-topper
{'madhavvamshibharath'}
boys^topper
{'madhav', 'madhavvamshibharath'}
{'sairam'}>=boys
False
girls.isdisjiont(boys)
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    girls.isdisjiont(boys)
AttributeError: 'set' object has no attribute 'isdisjiont'. Did you mean: 'isdisjoint'?
girls.isdisjoint(boys)
True
boys.isdisjoint(toppers)
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    boys.isdisjoint(toppers)
NameError: name 'toppers' is not defined. Did you mean: 'topper'?
boys.isdisjoint(topper)
False
boys.add({'praneeth','rohith','nivas'})
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    boys.add({'praneeth','rohith','nivas'})
TypeError: unhashable type: 'set'
boys.update({'praneeth','rohith','nivas'})
boys
{'rohith', 'nivas', 'sairam', 'praneeth', 'madhavvamshibharath'}
>>> {'rohith', 'nivas', 'sairam', 'praneeth', 'madhav','vamshi','bharath'}
{'madhav', 'rohith', 'nivas', 'sairam', 'bharath', 'praneeth', 'vamshi'}
>>> {'madhav', 'rohith', 'nivas', 'sairam', 'bharath', 'praneeth', 'vamshi'}
{'madhav', 'rohith', 'nivas', 'sairam', 'bharath', 'praneeth', 'vamshi'}
>>> boys.remove('sairam')
>>> boys
{'rohith', 'nivas', 'praneeth', 'madhavvamshibharath'}
>>> boys.pop()
'rohith'
>>> boys.discard('sairam')
>>> boys
{'nivas', 'praneeth', 'madhavvamshibharath'}
>>> sorted(boys)
['madhavvamshibharath', 'nivas', 'praneeth']
>>> boys={'rohith', 'nivas', 'sairam', 'praneeth', 'madhavvamshibharath'}
>>> boys
{'rohith', 'nivas', 'sairam', 'praneeth', 'madhavvamshibharath'}
>>> boy={'rohith', 'nivas', 'sairam', 'praneeth', 'madhav','vamshi','bharath'}
>>> boy
{'madhav', 'rohith', 'nivas', 'sairam', 'bharath', 'praneeth', 'vamshi'}
>>> sorted(boy)
['bharath', 'madhav', 'nivas', 'praneeth', 'rohith', 'sairam', 'vamshi']
>>> min(boy)
'bharath'
>>> max(boy)
'vamshi'
>>> len(boy)
7
>>> f=frozenset({1,2,3,4,5,5})
>>> f
frozenset({1, 2, 3, 4, 5})
>>> len(f)
5
>>> max(f)
5
>>> min(f)
1
>>> sum(f)
15
