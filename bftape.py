class bftape():
    def __init__(self, size=30_000):
        self.mem = bytearray(size)
        self.ptr = 0
        self.size = size
    
    def inc_pos(self):
        self.ptr += 1
        if self.ptr >= self.size:
            raise IndexError(f"Memory pointer overflow: {self.ptr} >= {self.size}")
    
    def dec_pos(self):
        self.ptr -= 1
        if self.ptr < 0:
            raise IndexError(f"Memory pointer underflow: {self.ptr} < 0")
    
    def inc_val(self):
        self.mem[self.ptr] = (self.mem[self.ptr] + 1) % 256
    
    def dec_val(self):
        self.mem[self.ptr] = (self.mem[self.ptr] - 1) % 256
    
    def read_val(self):
        return self.mem[self.ptr]
    
    def write_val(self, byte):
        self.mem[self.ptr] = byte % 256