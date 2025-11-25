from bflex import bflex
import bfarg
from bfexcu import bfexcu

file_path = bfarg.get_input()

if file_path is None:
    print("Brainfuck REPL. Type 'exit' to quit.")
    while True:
        line = input(">>> ")
        if line.strip().lower() == "exit":
            break
        lexer = bflex(line)
        executor = bfexcu(lexer)
        executor.run_brainfuck()
else:
    with open(file_path, "r") as f:
        data = f.read()
    lexer = bflex(data)
    executor = bfexcu(lexer)
    executor.run_brainfuck()
