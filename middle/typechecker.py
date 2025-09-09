from frontend.astNodes import VarDecl, Identifier, Program, PrintStmt, Number, BinaryOp

class TypeChecker:
    def __init__(self, symbol_table=None):
        # Default to an empty dict if no table is passed
        self.symbol_table = symbol_table if symbol_table is not None else {}

    def check(self, node):
        method_name = f"check_{type(node).__name__}"
        method = getattr(self, method_name, self.generic_check)
        return method(node)

    def generic_check(self, node):
        raise Exception(f"No check_{type(node).__name__} method")

    def check_Program(self, node: Program):
        for stmt in node.statements:
            self.check(stmt)

    def check_VarDecl(self, node: VarDecl):
        val_type = self.check(node.expr)  # FIXED from node.value → node.expr
        self.symbol_table[node.name] = val_type  # store type info
        return val_type

    def check_PrintStmt(self, node: PrintStmt):
        return self.check(node.expr)  # FIXED from node.value → node.expr

    def check_Identifier(self, node: Identifier):
        return self.symbol_table.get(node.name, "unknown")

    def check_Number(self, node: Number):
        return "number"

    def check_BinaryOp(self, node: BinaryOp):
        left_type = self.check(node.left)
        right_type = self.check(node.right)
        if left_type != right_type:
            raise Exception(f"Type mismatch: {left_type} vs {right_type}")
        return left_type
