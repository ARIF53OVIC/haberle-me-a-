
import socket

HOST = "127.0.0.1"
PORT = 9300

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen()
    print("[METROBÜS] Merkezden yönlendirme bekleniyor...")

    while True:
        conn, addr = server.accept()
        with conn:
            durak = conn.recv(1024).decode("utf-8")
            print(f"[METROBÜS] {durak} yönüne hareket başladı 🚍")
