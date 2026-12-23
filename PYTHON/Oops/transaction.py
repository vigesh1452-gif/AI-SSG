from abc import ABC,abstractmethod
class payment(ABC):
    @abstractmethod
    def process_payment(self,amount):
        self.amount=2000
        
    def display_message(self):
        print("payment procesing started")
        
class UPI(payment): 
    def process_payment(self,amount):
        self.amount=2000
        
    def display_message(self):
        self.amount=2000
        total=self.amount+(self.amount*0.02)
        print("total amount:",total)
        
class creditcard(payment):
    def process_payment(self,amount):
        self.amount=2000
        
    def display_message(self):
        self.amount=2000
        total=self.amount+(self.amount*0.05)
        print("total amount:",total)
        
class netbanking(payment):
    def process_payment(self,amount):
        self.amount=2000
        
    def display_message(self):
        self.amount=2000
        total=self.amount
        print("total charge:",total)
        
u=UPI()        
c=creditcard()
n=netbanking()

u.display_message()
c.display_message()
n.display_message()