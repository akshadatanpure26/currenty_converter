# Simple Currency Converter
 
def currency_converter(amount, from_currency, to_currency):
    # Fixed exchange rates (example values)
    rates = {
        'INR': 1,          # Base currency: Indian Rupee
        'USD': 0.012,      # 1 INR = 0.012 USD
        'EUR': 0.011,      # 1 INR = 0.011 EUR
        'GBP': 0.0095,     # 1 INR = 0.0095 GBP
    }
 
    if from_currency not in rates or to_currency not in rates:
        return "Currency not supported."
 
    # Convert amount to INR first, then to target currency
    amount_in_inr = amount / rates[from_currency]
    converted_amount = amount_in_inr * rates[to_currency]
 
    return round(converted_amount, 2)
 
 
# Example usage
print("Currency Converter")
print("Supported currencies: INR, USD, EUR, GBP")
 
amount = float(input("Enter amount: "))
from_curr = input("From currency: ").upper()
to_curr = input("To currency: ").upper()
 
result = currency_converter(amount, from_curr, to_curr)
print(f"{amount} {from_curr} = {result} {to_curr}")
 
 