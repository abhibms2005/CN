import socket, os

os.makedirs("server_files", exist_ok=True)
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", 5001))
print("UDP Server listening on 5001...")

while True:
    data, addr = s.recvfrom(1024)
    fname = os.path.basename(data.decode().strip())
    path = os.path.join("server_files", fname)
    if not os.path.isfile(path):
        s.sendto(b"NOT_FOUND", addr)
        continue
    s.sendto(b"OK", addr)
    with open(path, "rb") as f:
        while chunk := f.read(1024):
            s.sendto(chunk, addr)
    s.sendto(b"__EOF__", addr)