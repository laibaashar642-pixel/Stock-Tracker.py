def StockTracker():
    stock_prices={
       "AAPL": 180,
        "TSLA": 250,
        "AMZN": 135,
        "JPM": 155,
        "MSFT": 330,
        "GOOGL": 140,
        "NFLX": 410,
        "NVDA": 470,
        "META": 310,
        "INTC": 38
    }
    total_investment=0
    num_entries=int(input(f"How many stocks do you want to enter:"))
    for i in range(num_entries):
            name = input(f"\nEnter stock name #{i+1}: ").upper().strip()
            quantity=int(input("Enter the quantity  for {name}:"))
            if name in stock_prices:
              price=stock_prices[name]
              investment = price*quantity
              total_investment+=investment
              print(f"{name}: {quantity} shares × ${price} = ${investment}")
              
         
    print(f"\n💰 Total Investment Value: ${total_investment}")
StockTracker()
