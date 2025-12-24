import hashlib
import json
from time import time

class Blockchain:
    def __init__(self):
        self.chain = []
        self.new_block(previous_hash='1', proof=100) # Bloque Génesis

    def new_block(self, proof, previous_hash=None):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'proof': proof,
            'previous_hash': previous_hash or self.hash(self.chain[-1]),
        }
        self.chain.append(block)
        return block

    @staticmethod
    def hash(block):
        block_string = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    def proof_of_work(self, last_proof):
        proof = 0
        while self.valid_proof(last_proof, proof) is False:
            proof += 1
        return proof

    @staticmethod
    def valid_proof(last_proof, proof):
        guess = f'{last_proof}{proof}'.encode()
        guess_hash = hashlib.sha256(guess).hexdigest()
        return guess_hash[:4] == "0000" # Dificultad

bc = Blockchain()
print("Minando bloque 2...")
last_proof = bc.chain[-1]['proof']
proof = bc.proof_of_work(last_proof)
bc.new_block(proof)

print("\n--- ESTADO DE LA BLOCKCHAIN ---")
print(json.dumps(bc.chain, indent=2))
