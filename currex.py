#/usr/bin/env python3
"""
Currex - Real-time Currency Converter CLI
Usage: python currex.py <amount> <from_currency> <to_currency>
Example: python currex.py 5000 PKR USD
"""

import sys
import requests
from datetime import datetime

def get_exchange_rate(from_curr, to_curr):
    """Get real-time exchange rate using Frankfurter API"""
    url = f"https://api.frankfurter.dev/v1/latest?from={from_curr}&to={to_curr}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        rate = data['rates'][to_curr]
        return rate
    except Exception as e:
        print(f"Error fetching exchange rate: {e}")
        return None

def main():
    if len(sys.argv) != 4:
        print("Usage: python currex.py <amount> <FROM_CURRENCY> <TO_CURRENCY>")
        print("Example: python currex.py 5000 PKR USD")
        print("\nSupported currencies: PKR, USD, EUR, GBP, INR, SAR, AED, CAD, AUD, etc.")
        sys.exit(1)

    try:
        amount = float(sys.argv[1])
        from_curr = sys.argv[2].upper()
        to_curr = sys.argv[3].upper()
    except ValueError:
        print("Error: Amount must be a number!")
        sys.exit(1)

    print(f"\n🔄 Fetching latest rates for {from_curr} → {to_curr}...")
    
    rate = get_exchange_rate(from_curr, to_curr)
    
    if rate is None:
        print("❌ Failed to fetch exchange rates. Please try again later.")
        sys.exit(1)

    converted = amount * rate
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "="*50)
    print(f"💱 CURREX - Real Time Currency Converter")
    print("="*50)
    print(f"Amount     : {amount:,.2f} {from_curr}")
    print(f"Rate       : 1 {from_curr} = {rate:.4f} {to_curr}")
    print(f"Converted  : {converted:,.2f} {to_curr}")
    print(f"Time       : {timestamp}")
    print("="*50)
    print("Data from Frankfurter API (ECB + 84 central banks)")

if __name__ == "__main__":
    main()
