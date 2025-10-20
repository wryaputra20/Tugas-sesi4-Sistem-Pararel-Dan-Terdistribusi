import socket

# Konfigurasi Server
HOST = '127.0.0.1'  # 'localhost' atau IP Address server (misalnya: '192.168.1.10')
PORT = 65432        # Port yang akan didengarkan (harus lebih dari 1024 untuk port non-privileged)

def run_server():
    # 1. Membuat objek socket
    # AF_INET: menggunakan IPv4
    # SOCK_STREAM: menggunakan TCP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # Mengikat socket ke alamat dan port
        s.bind((HOST, PORT))
        
        # Mendengarkan koneksi masuk (maksimal 1 koneksi antri)
        s.listen()
        
        print(f"Server berjalan pada {HOST}:{PORT}")
        print("Menunggu koneksi dari klien...")
        
        # Menerima koneksi dari klien
        # 'conn' adalah socket baru untuk berkomunikasi dengan klien
        # 'addr' adalah alamat klien (IP dan port)
        conn, addr = s.accept()
        
        with conn:
            print(f"Terhubung dengan klien dari: {addr}")
            
            data = conn.recv(1024) # Menerima data dari klien dengan ukuran buffer 1024 bytes
            
            if data:
                # Menampilkan pesan yang diterima di terminal
                pesan_client = data.decode('utf-8')
                print(f"Pesan dari klien: {pesan_client}")
                
                balasan = "Pesan diterima. Terima kasih sudah terhubung!"
                conn.sendall(balasan.encode('utf-8'))
                
            print("Koneksi ditutup.")

if __name__ == '__main__':
    run_server()