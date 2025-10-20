# client.py
import socket

# Konfigurasi Server yang akan dihubungi
HOST = '127.0.0.1'  # Harus sama dengan HOST di server.py
PORT = 65432        # Harus sama dengan PORT di server.py

def run_client():
    # 1. Membuat objek socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            # Terhubung ke server
            s.connect((HOST, PORT))
            print(f"Berhasil terhubung ke server {HOST}:{PORT}")
            
            # Pesan yang akan dikirim
            pesan_kirim = "Halo Server, ini adalah pesan teks dari Client!"
            
            # Mengirim pesan teks ke server
            # Pesan harus di-encode ke bytes sebelum dikirim
            s.sendall(pesan_kirim.encode('utf-8'))
            print(f"Pesan terkirim: '{pesan_kirim}'")
            
            # Menerima balasan dari server
            data = s.recv(1024)
            
            # Menampilkan balasan dari server
            balasan_server = data.decode('utf-8')
            print(f"Balasan dari server: {balasan_server}")
            
        except ConnectionRefusedError:
            print("Gagal terhubung. Pastikan program server sudah berjalan.")
        except Exception as e:
            print(f"Terjadi kesalahan: {e}")

if __name__ == '__main__':
    run_client()
    