p = 17
q = 11
e = 3
M = 10

# Step 1
n = p * q
phi = (p - 1) * (q - 1)

# Step 2: Find d
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

d = mod_inverse(e, phi)

# Step 3: Encryption
C = pow(M, e, n)

# Step 4: Decryption
M_decrypted = pow(C, d, n)

print("n =", n)
print("phi(n) =", phi)
print("d =", d)
print("Ciphertext =", C)
print("Decrypted Message =", M_decrypted)
