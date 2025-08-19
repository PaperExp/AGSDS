import mmh3
import scheme.BitSet as BitSet

# impelement a bloom filter class
class BloomFilter(set):
    def __init__(self, size, hash_count) -> None:
        super(BloomFilter, self).__init__()
        self.bit_array = BitSet.BitSet(size)
        self.size = size
        self.hash_count = hash_count

    def __len__(self) -> int:
        return self.size
    
    def add(self, item):
        for seed in range(self.hash_count):
            index = mmh3.hash(item, seed) % self.size
            self.bit_array.set(index)
        return self
    
    def reset(self):
        self.bit_array = BitSet.BitSet(self.size)
    
    def toint(self):
        return self.bit_array.toint(0, self.size - 1)
    
    def compute(self, item):
        bitarray = BitSet.BitSet(self.size)
        for seed in range(self.hash_count):
            index = mmh3.hash(item, seed) % self.size
            bitarray.set(index)
        return bitarray.toint(0, self.size - 1)
    
    def __contains__(self, item) -> bool:
        out = True
        for seed in range(self.hash_count):
            index = mmh3.hash(item, seed) % self.size
            out = out and self.bit_array.test(index)
        return out
