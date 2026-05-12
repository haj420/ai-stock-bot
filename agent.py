# agent.py
import time
import pandas as pd
from apscheduler.schedulers.background import BackgroundScheduler
from trading_logic import get_data, process_features, decide, execute_trade

def run_cycle():
    data = get_data("AAPL")
    features = process_features(data)
    signal = decide(features)
    execute_trade(signal, "AAPL")

if __name__ == "__main__":
    scheduler = BackgroundScheduler()
    scheduler.add_job(run_cycle, "interval", minutes=5)
    scheduler.start()
    print("AI trading agent running on Raspberry Pi...")
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        scheduler.shutdown()
