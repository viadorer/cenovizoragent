from price_watcher import PriceWatcher

# Konfigurace
PRODUCT_URL = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
# Selektor pro books.toscrape.com
PRICE_SELECTOR = ".price_color" 
TARGET_PRICE = 60.0 # Cena je tam £51.77, takže by to mělo spustit alert

if __name__ == "__main__":
    print("Spouštím Price Watcher...")
    print(f"Sleduji: {PRODUCT_URL}")
    
    # Interval 10 sekund pro demo účely
    bot = PriceWatcher("KnihaBot", PRODUCT_URL, PRICE_SELECTOR, TARGET_PRICE, interval=10)
    bot.start()
