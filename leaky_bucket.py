cap = int(input("Bucket capacity: "))
rate = int(input("Output rate: "))
n = int(input("Intervals: "))

bucket = sent_tot = drop_tot = 0
print("Time | In | Acc | Drop | Sent | Rem")

for t in range(1, n + 1):
    inc = int(input(f"Packets at t={t}: "))
    acc = min(inc, cap - bucket)
    drop = inc - acc
    bucket += acc
    sent = min(bucket, rate)
    bucket -= sent
    drop_tot += drop
    sent_tot += sent
    print(f"{t:4} | {inc:2} | {acc:3} | {drop:4} | {sent:4} | {bucket:3}")

t = n
while bucket > 0:
    t += 1
    sent = min(bucket, rate)
    bucket -= sent
    sent_tot += sent
    print(f"{t:4} |  0 |   0 |    0 | {sent:4} | {bucket:3}")

print("Total Sent:", sent_tot, "Total Dropped:", drop_tot)