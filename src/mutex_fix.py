import threading
import time
import logging
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")

os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "mutex_log.txt")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

tiket = 50
lock = threading.Lock()

def beli_tiket(nama):
    global tiket

    with lock:  # mutex
        if tiket > 0:
            current = tiket
            time.sleep(0.01)
            tiket = current - 1
            logging.info(f"{nama} berhasil beli tiket. Sisa: {tiket}")
        else:
            logging.info(f"{nama} gagal, tiket habis!")

threads = []

for i in range(100):
    t = threading.Thread(target=beli_tiket, args=(f"User-{i}",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Sisa tiket akhir:", tiket)
print("Log tersimpan di:", LOG_FILE)