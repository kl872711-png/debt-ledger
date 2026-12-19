import zlib, struct
W = 1024
G = (10, 125, 90); WH = (255, 255, 255); SP = (205, 225, 218)
def px(x, y):
    if 250 <= x <= 774 and 210 <= y <= 814:
        if 694 <= x <= 774: return SP
        for ly in (330, 440, 550, 660):
            if 330 <= x <= 640 and ly <= y <= ly + 28: return G
        return WH
    return G
rows = bytearray()
for y in range(W):
    rows.append(0)
    for x in range(W): rows += bytes(px(x, y))
def ch(t, d):
    c = struct.pack(">I", len(d)) + t + d
    return c + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
png = (b"\x89PNG\r\n\x1a\n"
       + ch(b"IHDR", struct.pack(">IIBBBBB", W, W, 8, 2, 0, 0, 0))
       + ch(b"IDAT", zlib.compress(bytes(rows), 9))
       + ch(b"IEND", b""))
open("assets/icon-only.png", "wb").write(png)
print("تم")
