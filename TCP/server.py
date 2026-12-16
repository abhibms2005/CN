import socket, os

os.makedirs("server_files", exist_ok=True)
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("127.0.0.1", 5000))
s.listen(1)
print("TCP Server listening on 5000...")

while True:
    conn, addr = s.accept()
    fname = os.path.basename(conn.recv(1024).decode().strip())
    path = os.path.join("server_files", fname)
    if os.path.isfile(path):
        with open(path, "rb") as f:
            conn.sendall(b"OK\n" + f.read())
    else:
        conn.sendall(b"NOT_FOUND\nFile not found.")
    conn.close()