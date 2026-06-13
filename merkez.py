
import socket
import random
import time

HOST = "127.0.0.1"
PORT = 9100  # NVR portu

duraklar = ["Durak_1", "Durak_2", "Durak_3"]

while True:
    durak = random.choice(duraklar)
    seviye = random.randint(0, 100)
    veri = f"{durak}:{seviye}"
    print(f"[KAMERA] {veri} gönderiliyor...")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((HOST, PORT))
            s.sendall(veri.encode("utf-8"))
    except:
        print("[KAMERA] NVR bağlantısı kurulamadı!")
    time.sleep(5)
