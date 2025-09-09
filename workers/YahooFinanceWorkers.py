import threading
import requests
from lxml import html
import time
import random


class YahooFinancePriceScheduler(threading.Thread):
    def __init__(self, input_queue, **kwargs):
        super(YahooFinancePriceScheduler, self).__init__(**kwargs)
        self._input_queue = input_queue
        self.start()
    
    def run(self):
        while True:
            val = self._input_queue.get()
            if val == 'DONE':
                break
            yahooFinanceWorker = YahooFinanceWorker(symbol=val)
            price = yahooFinanceWorker.get_price()
            print(price)
            time.sleep(random.random())


class YahooFinanceWorker(threading.Thread):
    def __init__(self, symbol, **kwargs):
        super(YahooFinanceWorker, self).__init__(**kwargs)
        self._symbol = symbol
        base_url = 'https://finance.yahoo.com/quote/'
        self._url = f'{base_url}{self._symbol}'
        self.start()
    
    def get_price(self):
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
        try:
            # Disable automatic decompression by not including Accept-Encoding
            headers_no_compression = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Connection': 'keep-alive'
            }
            
            r = requests.get(self._url, headers=headers_no_compression, timeout=10)
            if r.status_code == 404:
                print(f"Symbol {self._symbol} not found (404)")
                return None
            elif r.status_code != 200:
                print(f"Error {r.status_code} for {self._symbol}")
                return None
            
            # Use the raw content directly
            page_contents = html.fromstring(r.content)
            price_elements = page_contents.xpath('//*[@id="main-content-wrapper"]/section[1]/div[2]/div[1]/section/div/section/div[1]/div[1]/span')
            if price_elements:
                price_text = price_elements[0].text.strip().replace(',', '')
                price = float(price_text)
                return price
            else:
                print(f"Could not find price for {self._symbol}")
                return None
        except Exception as e:
            print(f"Error fetching {self._symbol}: {e}")
            return None

    