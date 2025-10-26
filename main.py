# main.py
import sys
from scanner_lexer import Scanner
from parser import Parser
from interpreter import Interpreter

def run(source, interpreter):
    scanner = Scanner(source)
    tokens = scanner.scan_tokens()
    parser = Parser(tokens)
    ast = parser.parse()
    interpreter.interpret(ast)

def run_file(path: str):
    interpreter = Interpreter()
    try:
        with open(path, "r") as file:
            source = file.read()  # Read full file content
            run(source, interpreter)
    except FileNotFoundError:
        print(f"❌ Error: File '{path}' not found.")
    except Exception as e:
        print(f"❌ Error reading file: {e}")

def run_prompt():
    interpreter = Interpreter()
    buffer = ""
    while True:
        try:
            line = input("... " if buffer else ">>> ")
            if line.strip().lower() == "exit":
                break
            buffer += line + "\n"
            if buffer.count("{") == buffer.count("}"):
                run(buffer, interpreter)
                buffer = ""
        except EOFError:
            break

if __name__ == "__main__":
    if len(sys.argv) > 1:
        run_file(sys.argv[1])
    else:
        run_prompt()
