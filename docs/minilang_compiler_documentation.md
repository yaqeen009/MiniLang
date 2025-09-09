# MiniLang Compiler Documentation

This document provides an overview of the deliverables for each team member (Person A–E) in building the **MiniLang Compiler**. 
It explains the purpose and functionality of each component so team members can understand how the pieces fit together.

---

## Person A – Semantic Analyzer

### Overview
Person A developed the **semantic analysis** phase of the compiler.  
Semantic analysis ensures that programs written in MiniLang are **meaningful and valid** beyond just syntax correctness.  
It checks for issues like variable scope, undeclared identifiers, and correct usage of operators.

### Implementation Details
- Uses a **symbol table** (`self.symbol_table`) to keep track of declared variables.  
- Implements a **visitor-style architecture** where each AST node has a corresponding `analyze_<NodeName>` method.  
- Ensures variables are declared before use, and prevents redeclarations in the same scope.

### Core Components
- **Program Analysis**: Iterates over all statements.  
- **Block Handling**: Supports nested scopes via `enter_scope()` and `exit_scope()`.  
- **Variable Declarations**: Declared variables are added to the current scope. Errors are raised if redeclared.  
- **Identifier Checking**: Ensures identifiers are previously declared, otherwise raises exceptions.  
- **Expression Analysis**: Validates binary/unary operations, literals, and identifiers.  

### Key Benefits
- Guarantees **semantic correctness** before code generation.  
- Prevents common errors (undeclared/redeclared variables).  
- Establishes a structured scope management system.

---

## Person B – Abstract Syntax Tree (AST) & Type Checker

### Overview
Person B worked on defining the **AST nodes** for MiniLang, creating an **AST printer**, and implementing a **Type Checker**.

### AST Nodes
Defines node classes such as:  
- `Program`, `VarDecl`, `PrintStmt`, `IfStmt`, `WhileStmt`, `BlockStmt`  
- Expression nodes: `BinaryOp`, `UnaryOp`, `Number`, `Identifier`  

Each class models a construct in the MiniLang language.

### AST Printer
- Traverses the AST recursively.  
- Pretty-prints the structure with indentation.  
- Helpful for debugging and visualizing parsed programs.

### Semantic Analyzer Enhancements
- Manages **scopes** using a stack.  
- Handles nested blocks (`BlockStmt`).  
- Ensures correct variable usage.  
- Detects errors like redeclaration and undeclared identifiers.

### Type Checker
- Ensures **type consistency** across MiniLang programs.  
- Tracks variable types in a symbol table.  
- Validates binary operations: both operands must match in type.  
- Reports type mismatches.  

### Key Benefits
- Provides a **clear AST representation** for all MiniLang constructs.  
- Guarantees semantic and type correctness before code generation.  
- Improves debugging with structured AST visualization.

---

## Person C – Code Generation

### Overview
Person C implemented the **code generation phase** using **LLVM IR** via `llvmlite`.  
This transforms the validated AST into **low-level code** that can be compiled and executed.

### Implementation Details
- Uses `ir.Module` from `llvmlite` to build LLVM IR.  
- Defines a `main` function as the program entry point.  
- Supports `printf` integration for output.  
- Maintains a symbol table mapping variables to memory addresses.  

### Core Features
- **Program & Block**: Walks through all statements.  
- **Variable Declaration**: Allocates stack memory (`alloca`) and stores values.  
- **Printing**: Implements `print` via `printf` in LLVM IR.  
- **Expressions**: Generates LLVM IR for `+`, `-`, `*`, `/`, comparison operators.  
- **If Statements**: Creates LLVM basic blocks for `then`, `else`, and `merge`.  
- **While Loops**: Builds loop structure with condition, body, and continuation.  

### Example Generated IR
```llvm
define void @main() {
entry:
  %a = alloca i32
  store i32 5, i32* %a
  %b = alloca i32
  store i32 3, i32* %b
  %addtmp = add i32 5, 3
  call i32 (i8*, ...) @printf(i8* %fmt, i32 %addtmp)
  ret void
}
```

### Key Benefits
- Produces **low-level IR** suitable for optimization and compilation.  
- Leverages LLVM infrastructure for portability and performance.  
- Enables execution of MiniLang programs as native machine code.

---

## Person D – Runtime & Compiler Driver

### Overview
Person D worked on the **runtime support functions** and the **compiler driver script** that orchestrates the full compilation pipeline.

### Runtime (`runtime.c`)
```c
#include <stdio.h>

void print_int(int x) {
    printf("%d\n", x);
}
```
- Provides low-level support for printing integers.  
- Acts as a helper when linking LLVM IR with system libraries.

### Compiler Driver (`compiler.py`)
- Entry point for the compiler.  
- Takes a `.minilang` file as input.  
- Orchestrates all compiler phases:  
  1. **Lexing** – Converts source into tokens.  
  2. **Parsing** – Builds the AST.  
  3. **Semantic Analysis** – Validates correctness.  
  4. **AST Printing** – Debugging aid.  
  5. **Code Generation** – Emits LLVM IR.  
  6. **Compilation** – Uses `clang` to compile IR into an executable.

### Example Usage
```bash
python compiler.py tests/example.minilang
./output
```

### Key Benefits
- Provides a **single entry point** for the compiler.  
- Automates compilation all the way to executable.  
- Facilitates debugging with AST and LLVM IR outputs.

---

## Person E – Testing Framework

### Overview
Person E worked on the **testing infrastructure** to validate that the compiler works correctly.  
This includes:  
1. **Test programs** in MiniLang.  
2. A **test runner script** to automate execution and capture results.

### Test Programs
**Arithmetic:**
```plaintext
let a = 5;
let b = 3;
print a + b;
```
Expected output: `8`

**If Statement:**
```plaintext
let x = 10;
if x > 5 {
    print 1;
} else {
    print 0;
}
```
Expected output: `1`

**While Loop:**
```plaintext
let i = 0;
while i < 3 {
    print i;
    let i = i + 1;
}
```
Expected output:
```
0
1
2
```

### Test Runner (`test_runner.py`)
- Discovers `.minilang` files in `tests/` folder.  
- Runs each through the compiler.  
- Captures outputs and errors.  
- Reports results in a structured format.

### Example Run
```plaintext
[TEST] Running arithmetic.minilang...
[OUTPUT]
8
----------------------------------------
[TEST] Running if_stmt.minilang...
[OUTPUT]
1
----------------------------------------
[TEST] Running while_loop.minilang...
[OUTPUT]
0
1
2
----------------------------------------
```

### Key Benefits
- Automates testing of compiler features.  
- Ensures correctness across multiple constructs.  
- Provides a foundation for regression testing.

---

# Final Notes
Together, the contributions of Persons A–E form a **complete MiniLang compiler pipeline**:

1. **Lexing & Parsing** → Builds AST.  
2. **Semantic Analysis** → Validates program correctness.  
3. **Type Checking** → Ensures type safety.  
4. **Code Generation** → Emits LLVM IR.  
5. **Runtime Support** → Provides built-in functions.  
6. **Compiler Driver** → Automates the full pipeline.  
7. **Testing Framework** → Validates correctness.

This modular approach ensures clarity, maintainability, and extensibility for the MiniLang compiler project.
