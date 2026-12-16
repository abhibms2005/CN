import socket

fname = input("Enter filename: ").strip()
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.settimeout(2.0)

try:
    s.sendto(fname.encode(), ("127.0.0.1", 5001))
    status, _ = s.recvfrom(1024)
    if status != b"OK":
        print("File not found.")
    else:
        content = b""
        while (chunk := s.recvfrom(1024)[0]) != b"__EOF__":
            content += chunk
        with open("received_" + fname, "wb") as f:
            f.write(content)
        print("File contents:\n" + content.decode(errors="replace"))
except socket.timeout:
    print("Request timed out.")
finally:
    s.close()