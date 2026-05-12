#!/usr/bin/env python3
"""
AES-128 vs AES-256 benchmark for image encryption.
Run: python benchmark.py
"""

import os
import time
import numpy as np
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

def generate_test_data(size_mb):
    size_bytes = int(size_mb * 1024 * 1024)
    return os.urandom(size_bytes)

def benchmark_aes(data, key_size_bits):
    key = os.urandom(key_size_bits // 8)
    cipher = AES.new(key, AES.MODE_CBC)
    
    start = time.perf_counter()
    ciphertext = cipher.encrypt(pad(data, AES.block_size))
    enc_time = time.perf_counter() - start
    
    cipher_dec = AES.new(key, AES.MODE_CBC, cipher.iv)
    start = time.perf_counter()
    plaintext = unpad(cipher_dec.decrypt(ciphertext), AES.block_size)
    dec_time = time.perf_counter() - start
    
    data_mb = len(data) / (1024 * 1024)
    throughput = data_mb / enc_time
    return enc_time, dec_time, throughput

def main():
    sizes_mb = [0.1, 0.25, 0.5, 1.0, 2.0, 5.0, 10.0]
    results = []
    
    for size in sizes_mb:
        print(f"Testing {size} MB...")
        data = generate_test_data(size)
        
        # Warm-up
        benchmark_aes(data, 128)
        
        times128 = []
        times256 = []
        for _ in range(100):
            t128, _, _ = benchmark_aes(data, 128)
            t256, _, _ = benchmark_aes(data, 256)
            times128.append(t128)
            times256.append(t256)
        
        mean128 = np.mean(times128) * 1000
        mean256 = np.mean(times256) * 1000
        std128 = np.std(times128) * 1000
        std256 = np.std(times256) * 1000
        
        results.append((size, mean128, std128, mean256, std256))
        print(f"  AES-128: {mean128:.2f} ± {std128:.2f} ms")
        print(f"  AES-256: {mean256:.2f} ± {std256:.2f} ms")
    
    print("\n--- CSV Results ---")
    print("image_size_mb,aes128_mean_ms,aes128_std_ms,aes256_mean_ms,aes256_std_ms")
    for r in results:
        print(f"{r[0]},{r[1]:.2f},{r[2]:.2f},{r[3]:.2f},{r[4]:.2f}")

if __name__ == "__main__":
    main()