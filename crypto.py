import requests
import matplotlib.pyplot as plt
import seaborn as sns
import tkinter as tk
from tkinter import ttk
from datetime import datetime

# Function to fetch cryptocurrency exchange rates
def get_crypto_rate(crypto, currency):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={crypto}&vs_currencies={currency}"
    response = requests.get(url).json()
    return response.get(crypto, {}).get(currency, None)

# Function to fetch historical data
def get_historical_data(crypto, currency, days):
    url = f"https://api.coingecko.com/api/v3/coins/{crypto}/market_chart?vs_currency={currency}&days={days}"
    response = requests.get(url).json()
    return response.get("prices", [])

# Function to plot historical data
def plot_graph():
    crypto = crypto_var.get()
    currency = currency_var.get()
    days = int(time_period.get())
    data = get_historical_data(crypto, currency, days)
    if not data:
        result_label.config(text="Error fetching historical data")
        return
    dates = [datetime.utcfromtimestamp(entry[0] / 1000).strftime('%Y-%m-%d') for entry in data]
    prices = [entry[1] for entry in data]
    sns.set_style("whitegrid")  # Changed graph style
    plt.figure(figsize=(12, 6))
    sns.lineplot(x=dates, y=prices, marker='o', color='teal', label=f'{crypto.upper()} Price in {currency.upper()}')
    plt.fill_between(dates, prices, color='lightblue', alpha=0.3)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel(f'Price in {currency.upper()}', fontsize=12)
    plt.title(f'{crypto.upper()} Price Trend ({days} Days)', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.show()

# Function to convert crypto to fiat
def convert():
    crypto = crypto_var.get()
    currency = currency_var.get()
    amount = float(amount_entry.get())
    rate = get_crypto_rate(crypto, currency)
    if rate:
        total_value = amount * rate
        result_label.config(text=f"{amount} {crypto.upper()} = {total_value:.2f} {currency.upper()}")
    else:
        result_label.config(text="Error fetching rate")

# GUI Setup
root = tk.Tk()
root.title("Crypto Converter")
root.geometry("400x500")

crypto_var = tk.StringVar(value="bitcoin")
currency_var = tk.StringVar(value="usd")
amount_var = tk.StringVar(value="1")

tk.Label(root, text="Crypto Type").pack()
crypto_entry = ttk.Combobox(root, textvariable=crypto_var, values=["bitcoin", "ethereum", "dogecoin", "ripple", "litecoin", "cardano", "polkadot"])
crypto_entry.pack()

tk.Label(root, text="Fiat Currency").pack()
currency_entry = ttk.Combobox(root, textvariable=currency_var, values=["usd", "inr", "eur", "gbp", "cad", "aud", "jpy", "chf"])
currency_entry.pack()

tk.Label(root, text="Quantity").pack()
amount_entry = tk.Entry(root, textvariable=amount_var)
amount_entry.pack()

ttk.Button(root, text="Convert", command=convert).pack()
result_label = tk.Label(root, text="")
result_label.pack()

tk.Label(root, text="Select Time Period for Graph").pack()
time_period = ttk.Combobox(root, values=["7", "30", "365", "3650"], state="readonly")
time_period.pack()

ttk.Button(root, text="Show Graph", command=plot_graph).pack()

root.mainloop()
