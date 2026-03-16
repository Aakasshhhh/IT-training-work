class PaymentMethod:
    def pay(self, amount):
        raise NotImplementedError('subclasses must implement this method')

class CreditcardPayment(PaymentMethod):
    def pay(self, amount):
        return f'processing credit card payment of {amount}'
    
class PayPalPayment(PaymentMethod):
    def pay(self, amount):
        return f'processing paypal payment of {amount}'
    
class CryptoPayment(PaymentMethod):
    def pay(self, amount):
        return f'processing crypto payment of {amount}'
    
def process_payment(payment_method: PaymentMethod, amount):
    print(payment_method.pay(amount))

payments = [CreditcardPayment(), PayPalPayment(), CryptoPayment()]

for pay in payments:
    process_payment(pay, 500)
