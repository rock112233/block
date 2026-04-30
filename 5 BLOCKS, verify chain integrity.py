import hashlib
import datetime

# Block Class
class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = str(datetime.datetime.now())
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    # Function to calculate hash
    def calculate_hash(self):
        block_string = str(self.index) + self.timestamp + self.data + self.previous_hash
        return hashlib.sha256(block_string.encode()).hexdigest()


# Blockchain Class
class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    # Create first block (Genesis Block)
    def create_genesis_block(self):
        return Block(0, "Genesis Block", "0")

    # Get last block
    def get_latest_block(self):
        return self.chain[-1]

    # Add new block
    def add_block(self, data):
        previous_block = self.get_latest_block()
        new_block = Block(len(self.chain), data, previous_block.hash)
        self.chain.append(new_block)

    # Verify chain integrity
    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            # Check current hash
            if current.hash != current.calculate_hash():
                return False

            # Check linking
            if current.previous_hash != previous.hash:
                return False

        return True


# Create Blockchain
blockchain = Blockchain()

# Add 4 more blocks (total = 5)
blockchain.add_block("A -> B")
blockchain.add_block("B -> C")
blockchain.add_block("C -> D")
blockchain.add_block("D -> E")

# Print blockchain details
print("Blockchain:\n")
for block in blockchain.chain:
    print("Index:", block.index)
    print("Data:", block.data)
    print("Hash:", block.hash)
    print("Previous Hash:", block.previous_hash)
    print("-" * 50)

# Verify integrity
print("\nIs Blockchain Valid?", blockchain.is_chain_valid())
