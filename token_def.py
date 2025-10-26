from enum import Enum

class TokenType(Enum):
    LEFT_PAREN = "("
    RIGHT_PAREN = ")"
    PLUS = "+"
    MINUS = "-"
    TIMES = "*"
    DIV = "/"
    TRUE = "true"
    FALSE = "false"
    EQUAL = "="
    EQUAL_EQUAL = "=="
    BANG_EQUAL = "!="
    LESS = "<"
    LESS_EQUAL = "<="
    GREATER = ">"
    GREATER_EQUAL = ">="
    AND = "and"
    OR = "or"
    BANG = "!"
    NUMBER = "NUMBER"
    STRING = "STRING"
    IDENTIFIER = "IDENTIFIER"
    PRINT = "print"
    EOF = "EOF"
    LEFT_BRACE = "{"
    RIGHT_BRACE = "}"
    IF = "if"
    ELSE = "else"
    WHILE = "while"
    INPUT = "input"
    LEFT_BRACKET = "["
    RIGHT_BRACKET = "]"
    COMMA = ","
    DOT = "."



class Token:
    def __init__(self, type, lexeme, literal):
        self.type = type
        self.lexeme = lexeme
        self.literal = literal
    def __str__(self):
        return f"Token({self.type}, {self.lexeme}, {self.literal})"
