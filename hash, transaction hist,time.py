import hashlib
import json
from time import time

class Block:
    def __init__(self, index, transactions, timestamp, previous_hash):
        self.index = index
        self.transactions = transactions
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps({
            'index': self.index,
            'transactions': self.transactions,
            'timestamp': self.timestamp,
            'previous_hash': self.previous_hash
        }, sort_keys=True).encode()

        return hashlib.sha256(block_string).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = []
        self.current_transactions = []

        # Create genesis block
        self.create_block(previous_hash='0')

    def create_block(self, previous_hash):
        block = Block(
            index=len(self.chain) + 1,
            transactions=self.current_transactions,
            timestamp=time(),
            previous_hash=previous_hash
        )

        self.current_transactions = []
        self.chain.append(block)

        return block

    def add_transaction(self, sender, receiver, amount):
        self.current_transactions.append({
            'sender': sender,
            'receiver': receiver,
            'amount': amount
        })

        return self.last_block.index + 1

    @property
    def last_block(self):
        return self.chain[-1]


# --- Usage Example ---

blockchain = Blockchain()

# Add transactions
blockchain.add_transaction("Alice", "bob", 50)
blockchain.add_transaction("bob", "ben", 25)

# Create new block
block = blockchain.create_block(previous_hash=blockchain.last_block.hash)

# Print blockchain
for b in blockchain.chain:
    print("\nBlock Index:", b.index)
    print("Timestamp:", b.timestamp)
    print("Transactions:", b.transactions)
    print("Previous Hash:", b.previous_hash)
    print("Hash:", b.hash)
