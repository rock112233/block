from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.exceptions import InvalidSignature

def run_demonstration():
    # KEY GENERATION
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()

    pem_private = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.TraditionalOpenSSL,
        encryption_algorithm=serialization.NoEncryption()
    ).decode('utf-8')

    pem_public = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ).decode('utf-8')

    print(" STEP 1: KEY GENERATION")
    print("\n")
    print(f"PRIVATE KEY :\n{pem_private[:150]}...\n[Truncated for brevity]\n")
    print(f"PUBLIC KEY :\n{pem_public}")

    #DOCUMENT
    document_data = b"This is  Blockchain practical 1."
    print("\n")
    print(f"ORIGINAL DOCUMENT CONTENT:\n{document_data.decode()}")

    #SIGNING THE DOCUMENT
    signature = private_key.sign(
        document_data,
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
        hashes.SHA256()
    )
    print("\n")
    print(f"DIGITAL SIGNATURE (Hex):\n{signature.hex()[:100]}...")

    #VERIFICATION
    print("\n")
    print("STEP 2: VERIFICATION PROCESS")
    try:
        public_key.verify(
            signature,
            document_data,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256()
        )
        print("Verification Successful! The signature is valid.")
    except InvalidSignature:
        print("Verification Failed!")

    #TAMPERING SIMULATION (Changed 1 to 2 in the original document)
    print("\n")
    print("STEP 3: TAMPERING SIMULATION")
    tampered_data = b"This is  Blockchain practical 2."
    print(f"ALTERED CONTENT: {tampered_data.decode()}")

    try:
        public_key.verify(
            signature,
            tampered_data,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256()
        )
    except InvalidSignature:
        print("Tamper Detected! The signature does not match the altered data.")

if __name__ == "__main__":
    run_demonstration()
