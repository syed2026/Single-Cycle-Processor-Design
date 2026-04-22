class ALU:
    def operate(self, op, a, b, invert=False):
        if invert:
            a = 1 - a  # invert input A (used for NOT C)

        if op == "AND":
            return a & b
        elif op == "OR":
            return a | b
        else:
            raise ValueError("Unsupported operation")
