class upiPayment:
    def pay(self,amount):
        print(f"paid {amount} using UPI")
        
class CreditCard:
    def pay(self,amount):
        print(f"paid {amount} using credit card")
        
class DebitCard:
    def pay(self,amount):
        print(f"paid {amount} using debit card")

def make_payment(payment_method_type,amount):
    payment_method_type.pay(amount)
    
make_payment(upiPayment(),10000)
make_payment(CreditCard(),10000)
make_payment(DebitCard(),50000)

