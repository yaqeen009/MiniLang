from frontend.astNodes import (
    Program, VarDecl, PrintStmt, IfStmt, WhileStmt,
    BinaryOp, UnaryOp, Number, Identifier, BlockStmt
)

class SemanticAnalyzer:
    def __init__(self):
        self.scopes = [{}]  # stack of dicts for block scoping

    def enter_scope(self):
        self.scopes.append({})

    def exit_scope(self):
        self.scopes.pop()

    def current_scope(self):
        return self.scopes[-1]

    def analyze(self, node):
        method_name = f"analyze_{type(node).__name__}"
        method = getattr(self, method_name, self.generic_analyze)
        return method(node)

    def generic_analyze(self, node):
        raise Exception(f"No analyze_{type(node).__name__} method")

    # ---- Program ----
    def analyze_Program(self, node: Program):
        for stmt in node.statements:
            self.analyze(stmt)

    # ---- Block ----
    def analyze_BlockStmt(self, node: BlockStmt):
        self.enter_scope()
        for stmt in node.statements:
            self.analyze(stmt)
        self.exit_scope()

    # ---- Variable Declaration ----
    def analyze_VarDecl(self, node: VarDecl):
        scope = self.current_scope()
        if node.name in scope:
            raise Exception(f"Variable '{node.name}' already declared in this scope")
        scope[node.name] = None
        self.analyze(node.expr)

    # ---- Print ----
    def analyze_PrintStmt(self, node: PrintStmt):
        self.analyze(node.expr)

    # ---- If ----
    def analyze_IfStmt(self, node: IfStmt):
        self.analyze(node.condition)
        self.analyze(node.then_block)
        if node.else_block:
            self.analyze(node.else_block)

    # ---- While ----
    def analyze_WhileStmt(self, node: WhileStmt):
        self.analyze(node.condition)
        self.analyze(node.body)

    # ---- Expressions ----
    def analyze_BinaryOp(self, node: BinaryOp):
        self.analyze(node.left)
        self.analyze(node.right)

    def analyze_UnaryOp(self, node: UnaryOp):
        self.analyze(node.expr)

    def analyze_Number(self, node: Number):
        return "number"

    def analyze_Identifier(self, node: Identifier):
        for scope in reversed(self.scopes):
            if node.name in scope:
                return "identifier"
        raise Exception(f"Undeclared variable '{node.name}'")
