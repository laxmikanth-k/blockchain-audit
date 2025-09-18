import hashlib, json, time, os
import sys

BLOCKCHAIN_FILE = "blockchain.json"

class Blockchain:
    def __init__(self):
        self.chain = []
        if os.path.exists(BLOCKCHAIN_FILE):
            with open(BLOCKCHAIN_FILE, "r") as f:
                self.chain = json.load(f)
        else:
            # Create Genesis block
            self.create_block("Genesis Block", "000", "N/A")

    def create_block(self, event, commitHash, status):
        block = {
            "index": len(self.chain) + 1,
            "timestamp": time.ctime(),
            "event": event,
            "commitHash": commitHash,
            "status": status,
            "previousHash": self.chain[-1]["hash"] if self.chain else "0"
        }
        block["hash"] = self.hash(block)
        self.chain.append(block)
        self.save_chain()
        return block

    def hash(self, block):
        encoded = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded).hexdigest()

    def save_chain(self):
        with open(BLOCKCHAIN_FILE, "w") as f:
            json.dump(self.chain, f, indent=2)

# Command-line interface
if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python3 blockchain.py <event> <commitHash> <status>")
        exit(1)
    event, commitHash, status = sys.argv[1], sys.argv[2], sys.argv[3]
    bc = Blockchain()
    block = bc.create_block(event, commitHash, status)
    print(f"Block added: {block}")
