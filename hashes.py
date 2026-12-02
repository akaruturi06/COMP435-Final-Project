# DIRECTIONS FOR ADDING A NEW ALGORITHM
#
# 1. Create a function for the new algorithm you would like to add
# 2. Add the title (however you want it to appear on graphs) and function title you defined to the
#    'ALGORITHMS' dict at the bottom
# 3. Add the title and color you would like it to be plotted as to the 'COLORS' dict at the bottom

import hashlib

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

ALGORITHMS = {"FNV-1a":fnv1a_64, "SHA-256": sha256, "BLAKE2b": blake2b}
COLORS = {"FNV-1a": "tab:red", "SHA-256": "tab:blue", "BLAKE2b": "tab:green"}
