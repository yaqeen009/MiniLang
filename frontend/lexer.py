import re

# Token specification
TOKEN_SPEC = [
    ('NUMBER',   r'\d+'),
    ('LET',      r'let'),
    ('PRINT',    r'print'),
    ('IF',       r'if'),
    ('ELSE',     r'else'),
    ('WHILE',    r'while'),
    ('IDENT',    r'[a-zA-Z_]\w*'),
    ('EQ',       r'=='),
    ('NEQ',      r'!='),
    ('LTE',      r'<='),
    ('GTE',      r'>='),
    ('LT',       r'<'),
    ('GT',       r'>'),
    ('ASSIGN',   r'='),
    ('PLUS',     r'\+'),
    ('MINUS',    r'-'),
    ('MUL',      r'\*'),
    ('DIV',      r'/'),
    ('LPAREN',   r'\('),
    ('RPAREN',   r'\)'),
    ('SEMICOLON',r';'),
    ('LBRACE',   r'\{'),
    ('RBRACE',   r'\}'),
    ('SKIP',     r'[ \t\n]+'),  # Ignore spaces & newlines
    ('MISMATCH', r'.'),         # Any other character (error)
]

token_regex = '|'.join('(?P<%s>%s)' % pair for pair in TOKEN_SPEC)

class Lexer:
    def __init__(self, code):
        self.code = code
        self.tokens = []

    def tokenize(self):
        for match in re.finditer(token_regex, self.code):
            kind = match.lastgroup
            value = match.group()
            if kind == 'NUMBER':
                value = int(value)
            elif kind == 'SKIP':
                continue
            elif kind == 'MISMATCH':
                raise SyntaxError(f"Unexpected character: {value}")
            self.tokens.append((kind, value))
        return self.tokens


# Example usage
if __name__ == "__main__":
    program = """
    let x = 10;
    let y = 20;
    print x + y;
    """
    lexer_instance = Lexer(program)
    result = lexer_instance.tokenize()
    for token in result:
        print(token)
