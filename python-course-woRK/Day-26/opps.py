'''class Instagram:
    def login(self,username,password):
        self.username=username
        print(f"{self.username},welcome to the Instagram")

        
bharath=Instagram()
bharath.login('bharath',1234)

nithesh=Instagram()
nithesh.login('nithesh',1234)'''

class redbus:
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
        if redbus.seats[seatno]=='Booked':
             print("Already Booked")
        else:
             redbus.seats[seatno]='booked'
             print('successfully Booked')

anil=redbus()
anil.displayseats()
anil.booking(1)
anil.booking(7)
anil.booking(9)
anil.displayseats()
