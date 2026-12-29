"""Generate a noisy step edge and compare two 3x3 filters."""
from statistics import median, mean
from pathlib import Path
from random import Random

N = 64
rng = Random(17)
clean = [[40 if x < N//2 else 210 for x in range(N)] for y in range(N)]
noisy = [[rng.choice([0,255]) if rng.random() < 0.12 else p for p in row]
         for row in clean]


def filter_image(image, fn):
    out = [row[:] for row in image]
    for y in range(1,N-1):
        for x in range(1,N-1):
            out[y][x] = round(fn([image[j][i] for j in range(y-1,y+2)
                                  for i in range(x-1,x+2)]))
    return out


def error(image):
    return sum(abs(a-b) for u,v in zip(clean,image)
               for a,b in zip(u,v)) / N**2


images = [noisy,filter_image(noisy,mean),filter_image(noisy,median)]
assert error(images[2]) < error(images[1]) < error(noisy)
for name, image in zip(["noisy","mean","median"], images):
    print(name, round(error(image),3))
    pixels = bytes(p for row in image for p in row)
    Path(__file__).with_name(name+".pgm").write_bytes(
        f"P5\n{N} {N}\n255\n".encode()+pixels)

# Create a portable three-panel preview from the same pixel arrays.
import zlib
import struct


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data)))


raw = bytearray()
for y in range(N):
    row = bytes([255]*4).join(bytes(im[y]) for im in images)
    raw.extend((bytes([0]) + bytes(v for v in row for _ in range(4))) * 4)
header = struct.pack(">IIBBBBB", (3*N+8)*4, N*4, 8, 0, 0, 0, 0)
png = (bytes.fromhex("89504e470d0a1a0a") + chunk(b"IHDR",header)
       + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))
Path(__file__).with_name("comparison.png").write_bytes(png)
