from enum import IntEnum

class Token(IntEnum):
    PLUS = 1
    MINUS = 2
    SHIFTL = 3
    SHIFTR = 4
    SQUAREBL = 5
    SQUAREBR = 6
    INPUT = 7
    OUTPUT = 8

class InvaildToken(Exception):
    def __init__(self, item, line, pos, message="Lexer->Invalid Token"):
        self.item = item
        self.line = line
        self.pos = pos
        self.message = f"{message} '{item}' at line {line}, pos {pos}"
        super().__init__(self.message)

class UnexpectedToken(Exception):
    def __init__(self, token, line, pos, message="Lexer->Unexpected Token"):
        self.token = token
        self.line = line
        self.pos = pos
        self.message = f"{message} '{token}' at line {line}, pos {pos}"
        super().__init__(self.message)

class bflex:
    def __init__(self, text: str):
        self.lines = text.splitlines()
        self.line_count = len(self.lines)
        self.cur_line = 0
        self.pos = -1
        self.cur_line_len = len(self.lines[0]) if self.line_count > 0 else 0

    @staticmethod
    def translate(char) -> Token:
        table = {
            "+": Token.PLUS,
            "-": Token.MINUS,
            "<": Token.SHIFTL,
            ">": Token.SHIFTR,
            "[": Token.SQUAREBL,
            "]": Token.SQUAREBR,
            ",": Token.INPUT,
            ".": Token.OUTPUT
        }
        if char not in table:
            return None
        return table[char]

    def next(self) -> Token | None:
        while self.cur_line < self.line_count:
            self.pos += 1
            if self.pos >= self.cur_line_len:
                self.cur_line += 1
                self.pos = -1
                if self.cur_line < self.line_count:
                    self.cur_line_len = len(self.lines[self.cur_line])
                continue

            if self.cur_line_len == 0:
                continue

            char = self.lines[self.cur_line][self.pos]
            if char.isspace():
                continue

            tok = self.translate(char)
            if tok is None:
                raise InvaildToken(char, self.cur_line + 1, self.pos + 1)
            return tok

        return None 

    def expect(self, expected: Token):
        tok = self.next()
        if tok != expected:
            raise UnexpectedToken(tok, self.cur_line + 1, self.pos + 1)
    def getlinepos(self):
        return (self.cur_line, self.pos)
    def jumpto(self, line_num: int, pos: int):
        if 0 <= line_num < self.line_count:
            line_len = len(self.lines[line_num])
            if 0 <= pos < line_len:
                self.cur_line = line_num
                self.pos = pos
                self.cur_line_len = line_len
