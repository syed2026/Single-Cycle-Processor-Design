class ControlUnit:
    def decode(self, instruction):
        if instruction["op"] == "AND" and instruction.get("invert", False):
            return {"ALUOp": "AND", "invert": True, "RegWrite": 1}
        elif instruction["op"] == "AND":
            return {"ALUOp": "AND", "invert": False, "RegWrite": 1}
        elif instruction["op"] == "OR":
            return {"ALUOp": "OR", "invert": False, "RegWrite": 1}
        else:
            raise ValueError("Unknown instruction")
