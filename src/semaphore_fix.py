import threading
import time
import os

tiket = 50
semaphore = threading.Semaphore(1)

def beli_tiket(nama):
    global tiket

    semaphore.acquire()
    try:
        if tiket > 0:
            current = tiket
            time.sleep(0.01)
            tiket = current - 1
            print(f"{nama} beli tiket. Sisa: {tiket}")
        else:
            print(f"{nama} gagal")
    finally:
        semaphore.release()

threads = []

for i in range(100):
    t = threading.Thread(target=beli_tiket, args=(f"User-{i}",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Sisa tiket akhir:", tiket)