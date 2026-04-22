Single-Cycle Processor Simulation

This project implements a 32-bit single-cycle processor that supports basic logic operations (AND, OR) to evaluate a Boolean expression.

Boolean Expression:
Y = A·B + C'·D

Files:

alu.py → Performs ALU operations (AND, OR, input inversion for NOT)
register_file.py → Stores and retrieves register values
control_unit.py → Generates control signals (ALUOp, Invert, RegWrite)
processor.py → Integrates ALU, register file, and control unit
main.py → Executes the instruction sequence

Execution:
Run the following command:
python3 main.py

Description:
The processor executes instructions in a single cycle (Fetch → Decode → Execute → Write-back). The NOT operation is implemented using ALU input inversion instead of a separate instruction.

Output:
The program displays:

Instruction execution trace
Control signals for each instruction
Register values after each step
Final output (Y)

