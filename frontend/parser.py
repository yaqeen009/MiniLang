from frontend.astNodes import (
    Program, VarDecl, PrintStmt, BinaryOp, Number, Identifier,
    IfStmt, WhileStmt, BlockStmt
)

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else (None, None)

    def consume(self, expected_type=None):
        token = self.peek()
        if expected_type and token[0] != expected_type:
            raise SyntaxError(f"Expected {expected_type}, got {token}")
        self.pos += 1
        return token

    def parse(self):
        statements = []
        while self.pos < len(self.tokens):
            statements.append(self.statement())
        return Program(statements)

    def statement(self):
        tok_type, _ = self.peek()

        if tok_type == "LET":
            return self.let_statement()
        elif tok_type == "PRINT":
            return self.print_statement()
        elif tok_type == "IF":
            return self.if_statement()
        elif tok_type == "WHILE":
            return self.while_statement()
        elif tok_type == "IDENT":
            # Lookahead for assignment
            next_tok = self.tokens[self.pos + 1] if self.pos + 1 < len(self.tokens) else (None, None)
            if next_tok[0] == "ASSIGN":
                return self.assignment_statement()
            else:
                expr = self.expression()
                self.consume("SEMICOLON")
                return expr
        elif tok_type == "LBRACE":
            return self.block()
        else:
            raise SyntaxError(f"Unexpected statement start: {tok_type}")

    def block(self):
        self.consume("LBRACE")
        statements = []
        while self.peek()[0] != "RBRACE":
            statements.append(self.statement())
        self.consume("RBRACE")
        return BlockStmt(statements)

    def let_statement(self):
        self.consume("LET")
        name = self.consume("IDENT")[1]
        self.consume("ASSIGN")
        expr = self.expression()
        self.consume("SEMICOLON")
        return VarDecl(name, expr)

    def print_statement(self):
        self.consume("PRINT")
        expr = self.expression()
        self.consume("SEMICOLON")
        return PrintStmt(expr)

    def if_statement(self):
        self.consume("IF")
        condition = self.expression()
        then_block = self.block()

        # Optional else
        else_block = None
        if self.peek()[0] == "ELSE":
            self.consume("ELSE")
            else_block = self.block()

        return IfStmt(condition, then_block, else_block)

    def while_statement(self):
        self.consume("WHILE")
        condition = self.expression()
        body = self.block()
        return WhileStmt(condition, body)

    def assignment_statement(self):
        name = self.consume("IDENT")[1]
        self.consume("ASSIGN")
        expr = self.expression()
        self.consume("SEMICOLON")
        return VarDecl(name, expr)

    # ---- Expressions ----
    def expression(self):
        left = self.arith_expr()
        tok_type, tok_val = self.peek()
        if tok_type in ("GT", "LT", "GTE", "LTE", "EQ", "NEQ"):
            self.consume(tok_type)
            right = self.arith_expr()
            # Map token types to operators
            op_map = {
                "GT": ">", "LT": "<", "GTE": ">=", "LTE": "<=",
                "EQ": "==", "NEQ": "!="
            }
            return BinaryOp(left, op_map[tok_type], right)
        return left

    def arith_expr(self):
        left = self.term()
        while self.peek()[0] == "PLUS":
            self.consume("PLUS")
            right = self.term()
            left = BinaryOp(left, "+", right)
        return left

    def term(self):
        tok_type, tok_val = self.peek()
        if tok_type == "NUMBER":
            self.consume("NUMBER")
            return Number(tok_val)
        elif tok_type == "IDENT":
            self.consume("IDENT")
            return Identifier(tok_val)
        else:
            raise SyntaxError(f"Unexpected token in term: {tok_type}")
