from alu import ALU
from register_file import RegisterFile
from control_unit import ControlUnit

class Processor:
    def __init__(self):
        self.alu = ALU()
        self.rf = RegisterFile()
        self.control = ControlUnit()

    def execute(self, instruction):
        ctrl = self.control.decode(instruction)

        a = self.rf.read(instruction["rs"])
        b = self.rf.read(instruction["rt"])

        result = self.alu.operate(ctrl["ALUOp"], a, b, ctrl["invert"])

        if ctrl["RegWrite"]:
            self.rf.write(instruction["rd"], result)

        return result, ctrl
