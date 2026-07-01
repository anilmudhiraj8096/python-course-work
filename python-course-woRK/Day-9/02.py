Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
l=[]
l=list[]
SyntaxError: invalid syntax

l=list()
l=[1,2,3,4,5,5]
l
[1, 2, 3, 4, 5, 5]
type(l)
<class 'list'>
id(l)
1963878490816
l
[1, 2, 3, 4, 5, 5]
l.append(12)
l
[1, 2, 3, 4, 5, 5, 12]
id(l)
1963878490816
l=[1,2,34,44,'anil',[1,2,3],3+7j,(1,2,3),{1,3,55},{1:1,2:2}False]
SyntaxError: invalid syntax. Perhaps you forgot a comma?
l=[1,2,34,44,'anil',[1,2,3],3+7j,(1,2,3),{1,3,55},{1:1,2:2},False]
l
[1, 2, 34, 44, 'anil', [1, 2, 3], (3+7j), (1, 2, 3), {1, 3, 55}, {1: 1, 2: 2}, False]
name=['bharath','sairam','dheeraj','madhav','chaithanya']
name
['bharath', 'sairam', 'dheeraj', 'madhav', 'chaithanya']
gril['kavya','kavitha','anuhya','sarayu']
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    gril['kavya','kavitha','anuhya','sarayu']
NameError: name 'gril' is not defined
gril=['kavya','kavitha','anuhya','sarayu']
gril
['kavya', 'kavitha', 'anuhya', 'sarayu']
name+gril
['bharath', 'sairam', 'dheeraj', 'madhav', 'chaithanya', 'kavya', 'kavitha', 'anuhya', 'sarayu']
name
['bharath', 'sairam', 'dheeraj', 'madhav', 'chaithanya']
name[0]
'bharath'
name[2]
'dheeraj'
name[-1:-4:-1]
['chaithanya', 'madhav', 'dheeraj']
name[::-1]
['chaithanya', 'madhav', 'dheeraj', 'sairam', 'bharath']
['chaithanya', 'madhav', 'dheeraj', 'sairam', 'bharath']
['chaithanya', 'madhav', 'dheeraj', 'sairam', 'bharath']
sairam in names
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    sairam in names
NameError: name 'sairam' is not defined
sairam in name
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    sairam in name
NameError: name 'sairam' is not defined
name
['bharath', 'sairam', 'dheeraj', 'madhav', 'chaithanya']
"sairam" in name
True
name
['bharath', 'sairam', 'dheeraj', 'madhav', 'chaithanya']
sorted(name)
['bharath', 'chaithanya', 'dheeraj', 'madhav', 'sairam']
sorted(name,reverse=True)
['sairam', 'madhav', 'dheeraj', 'chaithanya', 'bharath']
max(name)
'sairam'
min(name)
'bharath'
len(name)
5
name
['bharath', 'sairam', 'dheeraj', 'madhav', 'chaithanya']
name[1]
'sairam'
name[1]='sairam'
name
['bharath', 'sairam', 'dheeraj', 'madhav', 'chaithanya']
'
SyntaxError: unterminated string literal (detected at line 1)
name
['bharath', 'sairam', 'dheeraj', 'madhav', 'chaithanya']
name[1]='saikumar'
name
['bharath', 'saikumar', 'dheeraj', 'madhav', 'chaithanya']
name.insert(2,'anil')
name
['bharath', 'saikumar', 'anil', 'dheeraj', 'madhav', 'chaithanya']
name.append('kkk')
name
['bharath', 'saikumar', 'anil', 'dheeraj', 'madhav', 'chaithanya', 'kkk']
name.extend('blue,cat,dog')
name
['bharath', 'saikumar', 'anil', 'dheeraj', 'madhav', 'chaithanya', 'kkk', 'b', 'l', 'u', 'e', ',', 'c', 'a', 't', ',', 'd', 'o', 'g']
name.extend('blue','cat','dog')
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    name.extend('blue','cat','dog')
TypeError: list.extend() takes exactly one argument (3 given)
name.extend(['blue','cat','dog'])
name
['bharath', 'saikumar', 'anil', 'dheeraj', 'madhav', 'chaithanya', 'kkk', 'b', 'l', 'u', 'e', ',', 'c', 'a', 't', ',', 'd', 'o', 'g', 'blue', 'cat', 'dog']
name.pop(6)
'kkk'
name.pop(7)
'l'
name.remove('blue')
name
['bharath', 'saikumar', 'anil', 'dheeraj', 'madhav', 'chaithanya', 'b', 'u', 'e', ',', 'c', 'a', 't', ',', 'd', 'o', 'g', 'cat', 'dog']
>>> name.del
SyntaxError: invalid syntax
>>> del name
>>> name
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    name
NameError: name 'name' is not defined
>>> l=[1,2,3,4,5,6,1,1,1,3,4,4,5]
>>> l.index(3)
2
>>> l.index(1)
0
>>> l.count(4)
3
>>> l=[1,2,3]
>>> m=l
>>> m
[1, 2, 3]
>>> m.append(10)
>>> l
[1, 2, 3, 10]
>>> l=m.copy()
>>> l
[1, 2, 3, 10]
>>> m
[1, 2, 3, 10]
>>> l.append(5)
>>> l
[1, 2, 3, 10, 5]
>>> m
[1, 2, 3, 10]
>>> m.reverse()
>>> m
[10, 3, 2, 1]
>>> sum(m)
16
