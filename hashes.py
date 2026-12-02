# DIRECTIONS FOR ADDING A NEW ALGORITHM
#
# 1. Create a function for the new algorithm you would like to add
# 2. Add the title (however you want it to appear on graphs) and function title you defined to the
#    'ALGORITHMS' dict at the bottom
# 3. Add the title and color you would like it to be plotted as to the 'COLORS' dict at the bottom

import hashlib
import zlib

def blake2b(data: bytes) -> bytes:
    return hashlib.blake2b(data).digest()

def sha256(data:bytes) -> bytes:
    return hashlib.sha256(data).digest()

# FNV1A-64: XOR function
def fnv1a_64(data: bytes) -> int:
    h = 0xcbf29ce48222325
    for byte in data:
        h^=byte
        h = (h*0x100000001b3) & 0xFFFFFFFFFFFFFFFF 
    return h.to_bytes(8, "big")

M32 = 0xFFFFFFFF


def md5(data: bytes) -> bytes:
    return hashlib.md5(data).digest()


def sha3_256(data: bytes) -> bytes:
    return hashlib.sha3_256(data).digest()


def crc32(data: bytes) -> bytes:
    return zlib.crc32(data).to_bytes(4, "big")


def adler32(data: bytes) -> bytes:
    return zlib.adler32(data).to_bytes(4, "big")


def djb2(data: bytes) -> bytes:
    h = 5381
    for byte in data:
        h = ((h << 5) + h + byte) & M32
    return h.to_bytes(4, "big")


def jenkins_oaat(data: bytes) -> bytes:
    h = 0
    for byte in data:
        h = (h + byte) & M32
        h = (h + (h << 10)) & M32
        h ^= h >> 6
    h = (h + (h << 3)) & M32
    h ^= h >> 11
    h = (h + (h << 15)) & M32
    return h.to_bytes(4, "big")

ALGORITHMS = {
    "FNV-1a": fnv1a_64,
    "SHA-256": sha256,
    "BLAKE2b": blake2b,
    "MD5": md5,
    "SHA3-256": sha3_256,
    "CRC32": crc32,
    "Adler-32": adler32,
    "djb2": djb2,
    "Jenkins": jenkins_oaat,
}
COLORS = {
    "FNV-1a": "tab:red",
    "SHA-256": "tab:blue",
    "BLAKE2b": "tab:green",
    "MD5": "tab:orange",
    "SHA3-256": "tab:purple",
    "CRC32": "tab:brown",
    "Adler-32": "tab:olive",
    "djb2": "tab:cyan",
    "Jenkins": "tab:pink",
}
