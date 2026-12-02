# FINISHED AND CLEANED

import hashlib
import time
import numpy as np
import matplotlib.pyplot as plt
from hashes import blake2b, sha256, fnv1a_64

def flip_bit(data: bytes, index: int):
    array = bytearray(data)
    byte_pos = index // 8
    bit_pos = index % 8
    array[byte_pos] ^= 1 << bit_pos
    return bytes(array)  

def avalanche_index_test(algorithm, password):
    differences = []
    byte_password = password.encode()
    num_bytes = len(byte_password) *8
    for i in range (num_bytes):
        flipped_password = flip_bit(byte_password, i)
        hashed_password = algorithm(byte_password)
        hashed_flipped = algorithm(flipped_password)
        diff = int.from_bytes(hashed_password, "big") ^ int.from_bytes(hashed_flipped, "big") 
        differences.append(bin(diff).count("1") / (len(hashed_flipped) * 8))
    return differences

def avalanche_cum_test(algorithm, password):
    differences = []
    byte_password = password.encode()
    num_bytes = len(byte_password) *8
    for i in range(num_bytes-1):
        i+=1
        flipped_password = byte_password
        for j in range (i):
            flipped_password = flip_bit(flipped_password, j)
        hashed_password = algorithm(byte_password)
        hashed_flipped = algorithm(flipped_password)
        diff = int.from_bytes(hashed_password, "big") ^ int.from_bytes(hashed_flipped, "big") 
        differences.append(bin(diff).count("1") / (len(hashed_flipped) * 8))
    return differences

def time_test(algorithm, password, iterations):
    times = []
    byte_password = password.encode()
    for i in iterations:
        start = time.perf_counter()
        for j in range(i):
            algorithm(byte_password)
        times.append(time.perf_counter()-start)
    return times

# for i in range (len(blake2b_iterations)):
#     start = time.perf_counter()
#     for j in range(blake2b_iterations[i]):
#         blake2b(b(password))
#     blake2b_times[i] = time.perf_counter() - start
    
