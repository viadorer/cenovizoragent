from agent import Agent
import requests
from bs4 import BeautifulSoup
import logging

class PriceWatcher(Agent):
    def __init__(self, name, url, selector, target_price, interval=60):
        super().__init__(name, interval)
        self.url = url
        self.selector = selector
        self.target_price = target_price
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

    def perform_task(self):
        self.logger.info(f"Kontroluji cenu na {self.url}...")
        try:
            response = requests.get(self.url, headers=self.headers)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            price_element = soup.select_one(self.selector)
            
            if price_element:
                price_text = price_element.get_text().strip()
                self.logger.info(f"Nalezena cena: {price_text}")
                
                # Jednoduchý parsing ceny - odstranění měny a mezer
                # Toto je potřeba upravit podle konkrétního formátu e-shopu
                try:
                    # Odstraníme vše kromě číslic a desetinné čárky/tečky
                    clean_price = ''.join(c for c in price_text if c.isdigit() or c in '.,')
                    # Nahradíme čárku tečkou pro float konverzi
                    clean_price = clean_price.replace(',', '.')
                    current_price = float(clean_price)
                    
                    if current_price <= self.target_price:
                        self.alert_user(current_price)
                    else:
                        self.logger.info(f"Cena {current_price} je stále nad cílovou {self.target_price}")
                except ValueError:
                    self.logger.error(f"Nepodařilo se převést cenu '{price_text}' na číslo.")
            else:
                self.logger.warning(f"Element s cenou (selektor: {self.selector}) nebyl nalezen.")
                
        except requests.RequestException as e:
            self.logger.error(f"Chyba při stahování stránky: {e}")

    def alert_user(self, price):
        msg = f"🎉 SLEVA! Cena klesla na {price}! ({self.url})"
        self.logger.info(msg)
        # Zde by se dalo přidat odeslání emailu nebo notifikace
        print(f"\n{'='*20}\n{msg}\n{'='*20}\n")
