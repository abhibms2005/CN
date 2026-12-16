import socket

fname = input("Enter filename: ").strip()
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("127.0.0.1", 5000))
s.sendall((fname + "\n").encode())

data = b""
while chunk := s.recv(4096):
    data += chunk
s.close()

status, content = data.split(b"\n", 1)
if status == b"OK":
    print("File contents:\n" + content.decode(errors="replace"))
else:
    print(status.decode() + ":", content.decode(errors="replace"))