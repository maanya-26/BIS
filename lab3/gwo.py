import random
import string

ciphertext = "XEBCOB QEFP FP X TFKKFJD COBCHBKKV"

# Standard English letter frequencies (%)
EXPECTED_FREQ = [
    8.17, 1.49, 2.78, 4.25, 12.70, 2.23, 2.02, 6.09, 6.97, 0.15,
    0.77, 4.03, 2.41, 6.75, 7.51, 1.93, 0.10, 5.99, 6.33, 9.06,
    2.76, 0.98, 2.36, 0.15, 1.97, 0.07
]

def decrypt(text, key):
    result = []
    for ch in text:
        if ch in string.ascii_uppercase:
            shifted = (ord(ch) - ord('A') - key) % 26
            result.append(chr(shifted + ord('A')))
        else:
            result.append(ch)
    return "".join(result)

def fitness_mse(key_float):
    key = int(round(key_float)) % 26
    decrypted = decrypt(ciphertext, key)
    letters = [ch for ch in decrypted if ch in string.ascii_uppercase]
    total = len(letters)
    mse = 0.0
    for i, letter in enumerate(string.ascii_uppercase):
        observed = (letters.count(letter) / total) * 100
        mse += (observed - EXPECTED_FREQ[i]) ** 2
    return mse / 26.0

num_wolves = 10
max_iter = 30
wolves = [random.uniform(0, 25) for _ in range(num_wolves)]

for t in range(max_iter):
    wolves.sort(key=fitness_mse)
    alpha, beta, delta = wolves[0], wolves[1], wolves[2]
    a = 2 - t * (2 / max_iter)

    for i in range(num_wolves):
        X = wolves[i]
        # Alpha update
        A1, C1 = 2 * a * random.random() - a, 2 * random.random()
        X1 = alpha - A1 * abs(C1 * alpha - X)
        # Beta update
        A2, C2 = 2 * a * random.random() - a, 2 * random.random()
        X2 = beta - A2 * abs(C2 * beta - X)
        # Delta update
        A3, C3 = 2 * a * random.random() - a, 2 * random.random()
        X3 = delta - A3 * abs(C3 * delta - X)

        wolves[i] = ((X1 + X2 + X3) / 3.0) % 26

wolves.sort(key=fitness_mse)
cracked_key = int(round(wolves[0])) % 26

print(f'Ciphertext : "{ciphertext}"')
print("Cryptanalysis complete!")
print(f"Cracked Encryption key : {cracked_key}")
print(f'Decrypted secret message : "{decrypt(ciphertext, cracked_key)}"')
