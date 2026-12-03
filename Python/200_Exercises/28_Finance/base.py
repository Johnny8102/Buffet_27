#Run "pip install yfinance" in a terminal

import yfinance as yf
thislist = ["RBLX","NVDA","AMZN","TSLA","SONY","MSFT","AAPL","GOOGL","WMT","U","FOX"]
for count in range (0,10):
    stock = yf.Ticker(thislist[count]) 
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price) 

    


