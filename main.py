import time
from workers.SleepyWorkers import SleepyWorker
from workers.SquareSumWorkers import SquareSumWorker
from workers.WikiWorker import WikiWorker
from workers.YahooFinanceWorkers import YahooFinanceWorker
from workers.YahooFinanceWorkers import YahooFinancePriceScheduler

from multiprocessing import Queue

def calculate_sum_squares(n):
    sum_squares = 0
    for i in range(n):
        sum_squares += i ** 2
    print(sum_squares)
    pass

def sleep_a_little(s):
    time.sleep(s)
    pass

def main():
    symbol_queue = Queue()
    scrapper_start_time = time.time()

    wikiWorker = WikiWorker()
    yahoo_finance_price_scheduler_threads = []
    num_yahoo_finance_price_workers = 4

    for i in range(num_yahoo_finance_price_workers):
        yahooFinancePriceScheduler = YahooFinancePriceScheduler(input_queue=symbol_queue)
        yahoo_finance_price_scheduler_threads.append(yahooFinancePriceScheduler)


    for symbol in wikiWorker.get_sp_500_companies():
        symbol_queue.put(symbol)


    for i in range(len(yahoo_finance_price_scheduler_threads)):
        symbol_queue.put('DONE')

    for i in range(len(yahoo_finance_price_scheduler_threads)):
        yahoo_finance_price_scheduler_threads[i].join()
        
    print(symbol_queue)
    print(symbol_queue.get())
    print('Sleeping took:', round(time.time() - scrapper_start_time, 1))

if __name__ == "__main__":
    main()