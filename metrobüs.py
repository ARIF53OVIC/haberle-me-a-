
import socket

HOST = "127.0.0.1"
PORT = 9200  # gelen
METROBUS_PORT = 9300  # gidecek

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as merkez_socket:
    merkez_socket.bind((HOST, PORT))
    merkez_socket.listen()
    print("[MERKEZ] NVR'dan gelenleri dinliyor...")

    while True:
        conn, addr = merkez_socket.accept()
        with conn:
            durak = conn.recv(1024).decode("utf-8")
            print(f"[MERKEZ] Yoğun durak: {durak}")
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as mb:
                    mb.connect((HOST, METROBUS_PORT))
                    mb.sendall(durak.encode("utf-8"))
            except:
                print("[MERKEZ] Metrobüs bağlantısı kurulamadı!")
