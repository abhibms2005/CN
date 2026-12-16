def crc_ccitt(data):
    crc = 0xFFFF
    for b in data:
        crc ^= b << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021 if crc & 0x8000 else crc << 1) & 0xFFFF
    return crc

data = input("Enter data: ").encode()
crc = crc_ccitt(data)
frame = data + crc.to_bytes(2, "big")
print(f"CRC: 0x{crc:04X} | Frame: {frame.hex().upper()}")

rx = bytearray(frame)
if input("Introduce error (y/n)? ").lower() == "y":
    rx[0] ^= 1

print("No error" if crc_ccitt(bytes(rx)) == 0 else "Error detected")