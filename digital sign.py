import hashlib
import time

class Block:
    def __init__(self, index, transactions, previous_hash):
        self.index = index
        self.timestamp = time.ctime() # Human-readable time
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # Combining all block data into a single string to hash
        block_string = f"{self.index}{self.timestamp}{self.transactions}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        # The first block in any blockchain is the 'Genesis Block'
        return Block(0, "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, transactions):
        prev_block = self.get_latest_block()
        new_block = Block(len(self.chain), transactions, prev_block.hash)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i-1]

            # Check if the block's own hash is still correct
            if current.hash != current.calculate_hash():
                return False

            # Check if it correctly points to the previous block
            if current.previous_hash != previous.hash:
                return False
        return True

# --- Testing the Blockchain ---

my_coin = Blockchain()

print("Mining block 1...")
my_coin.add_block({"from": "Alice", "to": "Bob", "amount": 50})

print("Mining block 2...")
my_coin.add_block({"from": "Bob", "to": "Charlie", "amount": 25})

# Displaying the chain
for block in my_coin.chain:
    print(f"\nBlock #{block.index}")
    print(f"Timestamp: {block.timestamp}")
    print(f"Transactions: {block.transactions}")
    print(f"Previous Hash: {block.previous_hash}")
    print(f"Hash: {block.hash}")

print(f"\nIs blockchain valid? {my_coin.is_chain_valid()}")
