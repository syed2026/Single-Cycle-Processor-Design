class RegisterFile:
    def __init__(self):
        self.registers = {}

    def write(self, reg, value):
        self.registers[reg] = value

    def read(self, reg):
        return self.registers.get(reg, 0)

    def dump(self):
        return self.registers
