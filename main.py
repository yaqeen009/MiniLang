import sys
import subprocess
from frontend.lexer import Lexer
from frontend.parser import Parser
from frontend.astNodes import ASTPrinter
from middle.semantic import SemanticAnalyzer
from backend.codegen import CodeGenerator

def main():
    if len(sys.argv) != 2:
        print("Usage: python compiler.py <source_file>")
        sys.exit(1)

    source_file = sys.argv[1]

    # Read source code
    with open(source_file, "r") as f:
        source_code = f.read()

    # Lexing
    lexer = Lexer(source_code)
    tokens = lexer.tokenize()

    # Parsing
    parser = Parser(tokens)
    ast = parser.parse()

    # Semantic Analysis
    SemanticAnalyzer().analyze(ast)

    # Print AST for debugging
    print("=== Abstract Syntax Tree ===")
    ASTPrinter().visit(ast)

    # Code Generation (LLVM IR)
    codegen = CodeGenerator()
    llvm_ir = codegen.generate(ast)

    # Save IR to file
    with open("output.ll", "w") as f:
        f.write(str(llvm_ir))

    print("\n=== LLVM IR Generated ===")
    print(llvm_ir)

    # Compile IR to executable using clang
    subprocess.run(["clang", "output.ll", "-o", "output"], check=True)

    print("\n✅ Compilation successful! Run './output' to execute your program.")

if __name__ == "__main__":
    main()
