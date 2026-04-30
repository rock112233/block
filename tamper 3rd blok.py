import hashlib
import datetime

class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = str(datetime.datetime.now())
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = str(self.index) + self.timestamp + self.data + self.previous_hash
        return hashlib.sha256(block_string.encode()).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        previous_block = self.get_latest_block()
        new_block = Block(len(self.chain), data, previous_block.hash)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():
                return False

            if current.previous_hash != previous.hash:
                return False

        return True


blockchain = Blockchain()
blockchain.add_block("A -> B")
blockchain.add_block("B -> C")
blockchain.add_block("C -> D")
blockchain.add_block("D -> E")

print("Before Tampering:")
print("Is Blockchain Valid?", blockchain.is_chain_valid())

print("\nTampering with Block 2 (3rd block)...")
blockchain.chain[2].data = "Hacked Data"

print("\nAfter Tampering:")
for block in blockchain.chain:
    print(f"Index: {block.index}, Data: {block.data}, Hash: {block.hash}")

print("\nIs Blockchain Valid?", blockchain.is_chain_valid())
