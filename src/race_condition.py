import threading
import time
import logging
import os

# otomatis cari folder project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")

# buat folder logs kalau belum ada
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "race_log.txt")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

tiket = 50

def beli_tiket(user):
    global tiket

    if tiket > 0:
        current = tiket
        print(f"{user} baca tiket: {current}")  # DEBUG
        time.sleep(0.05)
        tiket = current - 1
        print(f"{user} beli tiket → sisa: {tiket}")  # DEBUG
        logging.info(f"{user} berhasil beli tiket. Sisa: {tiket}")
    else:
        print(f"{user} gagal (habis)")
        logging.info(f"{user} gagal, tiket habis!")

threads = []

for i in range(200):
    t = threading.Thread(target=beli_tiket, args=(f"User-{i}",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Sisa tiket akhir:", tiket)
print("Log tersimpan di:", LOG_FILE)