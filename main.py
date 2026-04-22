from processor import Processor

# Initialize processor
cpu = Processor()

# Inputs
cpu.rf.write("t0", 1)  # A
cpu.rf.write("t1", 1)  # B
cpu.rf.write("t2", 0)  # C
cpu.rf.write("t3", 1)  # D

# Program
program = [
    {"op": "AND", "rd": "t4", "rs": "t0", "rt": "t1"},
    {"op": "AND", "rd": "t6", "rs": "t2", "rt": "t3", "invert": True},
    {"op": "OR",  "rd": "t0", "rs": "t4", "rt": "t6"}
]

# Execute
for i, instr in enumerate(program):
    result, ctrl = cpu.execute(instr)
    print(f"Step {i+1}: {instr}")
    print(f"Result: {result}")
    print(f"Control: {ctrl}")
    print(f"Registers: {cpu.rf.dump()}")
    print("-----")

print("Final Output (Y):", cpu.rf.read("t0"))
