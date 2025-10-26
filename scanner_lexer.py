# --- Full Updated scanner_lexer.py with Decimal Support ---
from token_def import Token, TokenType

class Scanner:
    def __init__(self, source):
        self.source = source
        self.tokens = []
        self.current = 0

    def scan_tokens(self):
        while self.current < len(self.source):
            char = self.source[self.current]
            if char.isspace():
                self.current += 1
                continue
            if char.isdigit():
                self.scan_number()
            elif char in "+-*/()=!<>:{}[],.":
                self.scan_operator()
            elif char in "\"'":
                self.scan_string()
            elif char.isalpha():
                self.scan_keyword()
            else:
                self.current += 1  # skip unknowns
        self.tokens.append(Token(TokenType.EOF, "", None))
        return self.tokens

    def scan_string(self):
        quote = self.source[self.current]
        self.current += 1
        start = self.current
        while self.current < len(self.source) and self.source[self.current] != quote:
            self.current += 1
        if self.current >= len(self.source):
            raise Exception("Unterminated string.")
        value = self.source[start:self.current]
        self.current += 1
        self.tokens.append(Token(TokenType.STRING, value, value))

    def scan_number(self):
        num = ""
        while self.current < len(self.source) and self.source[self.current].isdigit():
            num += self.source[self.current]
            self.current += 1

        if self.current < len(self.source) and self.source[self.current] == ".":
            num += "."
            self.current += 1
            while self.current < len(self.source) and self.source[self.current].isdigit():
                num += self.source[self.current]
                self.current += 1

        self.tokens.append(Token(TokenType.NUMBER, num, float(num)))

    def scan_operator(self):
        c = self.source[self.current]
        peek = self.peek()
        if c == "=" and peek == "=":
            self.tokens.append(Token(TokenType.EQUAL_EQUAL, "==", None))
            self.current += 2
        elif c == "=":
            self.tokens.append(Token(TokenType.EQUAL, "=", None))
            self.current += 1
        elif c == "!" and peek == "=":
            self.tokens.append(Token(TokenType.BANG_EQUAL, "!=", None))
            self.current += 2
        elif c == "<":
            self.tokens.append(Token(TokenType.LESS_EQUAL if peek == "=" else TokenType.LESS, c + (peek if peek == "=" else ""), None))
            self.current += 2 if peek == "=" else 1
        elif c == ">":
            self.tokens.append(Token(TokenType.GREATER_EQUAL if peek == "=" else TokenType.GREATER, c + (peek if peek == "=" else ""), None))
            self.current += 2 if peek == "=" else 1
        elif c == "!":
            self.tokens.append(Token(TokenType.BANG, "!", None))
            self.current += 1
        elif c in "+-*/(){}[]":
            token_type = {
                '+': TokenType.PLUS,
                '-': TokenType.MINUS,
                '*': TokenType.TIMES,
                '/': TokenType.DIV,
                '(': TokenType.LEFT_PAREN,
                ')': TokenType.RIGHT_PAREN,
                '{': TokenType.LEFT_BRACE,
                '}': TokenType.RIGHT_BRACE,
                '[': TokenType.LEFT_BRACKET,
                ']': TokenType.RIGHT_BRACKET
            }[c]
            self.tokens.append(Token(token_type, c, None))
            self.current += 1
        elif c == ",":
            self.tokens.append(Token(TokenType.COMMA, ",", None))
            self.current += 1
        elif c == ".":
            self.tokens.append(Token(TokenType.DOT, ".", None))
            self.current += 1

    def scan_keyword(self):
        word = ""
        while self.current < len(self.source) and (self.source[self.current].isalnum() or self.source[self.current] == "_"):
            word += self.source[self.current]
            self.current += 1
        keywords = {
            "true": TokenType.TRUE,
            "false": TokenType.FALSE,
            "and": TokenType.AND,
            "or": TokenType.OR,
            "print": TokenType.PRINT,
            "if": TokenType.IF,
            "else": TokenType.ELSE,
            "while": TokenType.WHILE,
            "input": TokenType.INPUT
        }
        if word in keywords:
            self.tokens.append(Token(keywords[word], word, word))
        else:
            self.tokens.append(Token(TokenType.IDENTIFIER, word, None))

    def peek(self):
        if self.current + 1 >= len(self.source):
            return '\0'
        return self.source[self.current + 1]
