
'''class train:
    def _init_(self,username):
     self.username=username
     print(f"welcome to{self.username}'s composity")
     train.banner()
    seats={}
    for i in range (1,11):
        if i%3==0:
            seats[i]='Booked'
        else:
            seats[i]='Available'

            
    @classmethod
    def displayseats(cls):
        for i in cls.seats:
             print({f'{i}{cls.seats[i]}'})
    def booking(self,seatno):
        if train.seats[seatno]=='Booked':
             print("Already Booked")
        else:
             redbus.seats[seatno]='booked'
             print(f'Hello {self.username} you have s')
    @staticmethod
    def banner():
             print("20% discount is going on for ap/ts routes")

anil=redbus()
anil.displayseats()
anil.booking(1)
anil.booking(7)
anil.booking(9)
anil.displayseats()

class Linkedin:
    def __init__(self,name,email,password):
        self.name=name
        self.email=email
        self.password=password
        print(f"Welcome to the Linkedin {self.name}")


anil=Linkedin("anil","anilmudhiraj@.com","anil@8096")


class Linkedin:
    def __init__(self,name,email,password):
        self.name=name
        self._email=email
        self.__password=password
        print(f"Welcome to the Linkedin {self.name}")
    @property
    def accessemail(self):
        return self._email
    def getpassword(self):
        return self.__password


anil=Linkedin("anil","anilmudhiraj@.com","anil@8096")
print(anil.name)
print(anil.accessemail)
print(anil.getpassword())




class Linkedin:
    def __init__(self,name,email,password):
        self.name=name
        self._email=email
        self.__password=password
        print(f"Welcome to the Linkedin {self.name}")
    @property
    def accessemail(self):
        return self._email
    @accessemail.setter
    def accessemail(self,newemail):
        self._email=newemail
    def accesspas(self):
        return self.__password
    
    def setpas(self,newpas):
        self.__password=newpas


anil=Linkedin("anil","anilmudhiraj@.com","anil@8096")
print(anil.name)
anil.username="arun"
print(anil.username)
print(anil.accessemail)
anil.accessemail="arunmudhiraj@7672.com"
print(anil.accessemail)
print(anil.accesspas())
anil.setpas("arun@7815")
print(anil.accesspas())'''


class book:
    def __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price
    def display_info(self):
        print(f"title:{self.title},author{self.author},price$:{self.price}")
a=book('title','author','price')
a.display_info()
a.title='cal on wild'
a.display_info()


        
        
        



































