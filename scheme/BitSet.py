import array

# impelement a BitSet class
class BitSet:
    def __init__(self, capacity) -> None:
        self.unit_size = 8
        self.unit_count = int((capacity + self.unit_size - 1) / self.unit_size)
        self.capacity = capacity
        self.arr = array.array('B', [0] * self.unit_count)

    # get if any bit is set
    def any(self) -> bool:
        for a in self.arr:
            if a != 0:
                return True
        return False
    
    # get if all bit is set
    def all(self):
        for a in self.arr:
            if a != 0xff:
                return False
        return True
    
    # get if all bit is 0
    def none(self):
        for a in self.arr:
            if a != 0:
                return False
        return True
    
    # count the number of set bits
    def count(self):
        return sum([bin(a).count('1') for a in self.arr])
    
    # bit size
    def size(self):
        return self.unit_size * self.unit_count
    
    # get pos bit
    def get(self, pos : int):
        index = int(pos / self.unit_size)
        offset = self.unit_size - pos % self.unit_size - 1
        return (self.arr[index] >> offset) & 1

    # get if pos is set
    def test(self, pos : int):
        return self.get(pos) == 1
    
    # set pos bit
    def set(self, pos : int):
        index = int(pos / self.unit_size)
        offset = self.unit_size - pos % self.unit_size - 1
        self.arr[index] |= 1 << offset

    # reset pos to 0 if pos >= 0, otherwise reset all bits to 0
    def reset(self, pos : int = -1):
        if pos >= 0:
            index = int(pos / self.unit_size)
            offset = pos % self.unit_size
            self.arr[index] &= ~(1 << offset)
        else:
            for i in range(self.unit_count):
                self.arr[i] = 0

    # flip pos bit if pos >= 0, otherwise flip all bits
    def flip(self, pos : int = -1):
        if pos >= 0:
            index = int(pos / self.unit_size)
            offset = pos % self.unit_size
            self.arr[index] ^= 1 << offset
        else:
            for i in range(self.unit_count):
                self.arr[i] ^= 0xff

    # get the int value of [begin, end]
    def toint(self, begin : int, end : int):
        if begin < 0 or end >= self.capacity or begin > end:
            raise Exception("out of range")
        
        ret = int.from_bytes(self.arr, byteorder='big') >> (self.unit_count * self.unit_size - self.capacity)
        ret >>= self.capacity - end - 1
        ret &= (1 << (end - begin + 1)) - 1
        return ret

    def __str__(self) -> str:
        b = ""
        for a in self.arr:
            b += bin(a)[2:].zfill(8) + ' '
        b = b[0 : self.capacity + self.unit_count - 1]
        return "[" + b + "]"

if __name__ == '__main__':
    bs = BitSet(100)
    print(bs)
    bs.set(50)
    print(bs)
    bs.set(0)
    print(bs)
    bs.set(99)
    print(bs)
    print(bin(bs.toint(0, 99)))