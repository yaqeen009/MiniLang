class Program:
    def __init__(self, statements):
        self.statements = statements

class VarDecl:
    def __init__(self, name, expr):
        self.name = name
        self.expr = expr

class PrintStmt:
    def __init__(self, expr):
        self.expr = expr

class IfStmt:
    def __init__(self, condition, then_block, else_block=None):
        self.condition = condition
        self.then_block = then_block
        self.else_block = else_block

class WhileStmt:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

class BlockStmt:
    def __init__(self, statements):
        self.statements = statements

class BinaryOp:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class UnaryOp:
    def __init__(self, op, expr):
        self.op = op
        self.expr = expr

class Number:
    def __init__(self, value):
        self.value = value

class Identifier:
    def __init__(self, name):
        self.name = name

class ASTPrinter:
    def visit(self, node, indent=0):
        prefix = "  " * indent
        if node is None:
            print(f"{prefix}None")
        elif isinstance(node, list):
            for n in node:
                self.visit(n, indent)
        elif hasattr(node, "__dict__"):
            print(f"{prefix}{node.__class__.__name__}")
            for key, value in node.__dict__.items():
                print(f"{prefix}  {key}:")
                self.visit(value, indent + 2)
        else:
            print(f"{prefix}{node}")
