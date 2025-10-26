
from token_def import TokenType
from ast_nodes import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.current = 0

    def parse(self):
        statements = []
        while not self.is_at_end():
            statements.append(self.statement())
        return statements

    def statement(self):
        if self.match(TokenType.PRINT):
            return PrintStmt(self.expression())
        if self.match(TokenType.IF):
            return self.if_statement()
        if self.match(TokenType.WHILE):
            return self.while_statement()
        if self.match(TokenType.LEFT_BRACE):
            return Block(self.block())
        return ExpressionStmt(self.expression())

    def block(self):
        statements = []
        while not self.check(TokenType.RIGHT_BRACE) and not self.is_at_end():
            statements.append(self.statement())
        self.consume(TokenType.RIGHT_BRACE, "Expected '}' after block.")
        return statements

    def if_statement(self):
        self.consume(TokenType.LEFT_PAREN, "Expected '(' after 'if'.")
        condition = self.expression()
        self.consume(TokenType.RIGHT_PAREN, "Expected ')' after condition.")
        then_branch = self.statement()
        else_branch = None
        if self.match(TokenType.ELSE):
            else_branch = self.statement()
        return IfStmt(condition, then_branch, else_branch)

    def while_statement(self):
        self.consume(TokenType.LEFT_PAREN, "Expected '(' after 'while'.")
        condition = self.expression()
        self.consume(TokenType.RIGHT_PAREN, "Expected ')' after condition.")
        body = self.statement()
        return WhileStmt(condition, body)

    def expression(self):
        expr = self.or_expression()
        if self.match(TokenType.EQUAL):
            if not isinstance(expr, Variable):
                raise Exception("Invalid assignment target.")
            value = self.expression()
            return Assign(expr.name, value)
        return expr

    def or_expression(self):
        expr = self.and_expression()
        while self.match(TokenType.OR):
            operator = self.previous()
            right = self.and_expression()
            expr = Binary(expr, operator, right)
        return expr

    def and_expression(self):
        expr = self.equality()
        while self.match(TokenType.AND):
            operator = self.previous()
            right = self.equality()
            expr = Binary(expr, operator, right)
        return expr

    def equality(self):
        expr = self.comparison()
        while self.match(TokenType.EQUAL_EQUAL, TokenType.BANG_EQUAL):
            operator = self.previous()
            right = self.comparison()
            expr = Binary(expr, operator, right)
        return expr

    def comparison(self):
        expr = self.term()
        while self.match(TokenType.LESS, TokenType.GREATER, TokenType.LESS_EQUAL, TokenType.GREATER_EQUAL):
            operator = self.previous()
            right = self.term()
            expr = Binary(expr, operator, right)
        return expr

    def term(self):
        expr = self.factor()
        while self.match(TokenType.PLUS, TokenType.MINUS):
            operator = self.previous()
            right = self.factor()
            expr = Binary(expr, operator, right)
        return expr

    def factor(self):
        if self.match(TokenType.BANG, TokenType.MINUS):
            operator = self.previous()
            right = self.factor()
            return Unary(operator, right)
        expr = self.primary()
        while self.match(TokenType.TIMES, TokenType.DIV):
            operator = self.previous()
            right = self.primary()
            expr = Binary(expr, operator, right)
        return expr

    def primary(self):
        if self.match(TokenType.TRUE):
            return Literal(True)
        if self.match(TokenType.FALSE):
            return Literal(False)
        if self.match(TokenType.NUMBER):
            return Literal(self.previous().literal)
        if self.match(TokenType.STRING):
            return Literal(self.previous().literal)
        if self.match(TokenType.LEFT_BRACKET):
            elements = []
            if not self.check(TokenType.RIGHT_BRACKET):
                while True:
                    elements.append(self.expression())
                    if not self.match(TokenType.COMMA):
                        break
            self.consume(TokenType.RIGHT_BRACKET, "Expected ']' after list elements")
            return ListLiteral(elements)
        if self.match(TokenType.IDENTIFIER):
            expr = Variable(self.previous())
            while True:
                if self.match(TokenType.LEFT_BRACKET):
                    index = self.expression()
                    self.consume(TokenType.RIGHT_BRACKET, "Expected ']' after index")
                    expr = ListAccess(expr, index)
                elif self.match(TokenType.DOT):
                    method_token = self.consume(TokenType.IDENTIFIER, "Expected method name after '.'")
                    self.consume(TokenType.LEFT_PAREN, "Expected '(' after method name")
                    arg = self.expression()
                    self.consume(TokenType.RIGHT_PAREN, "Expected ')' after argument")
                    expr = ListMethodCall(expr, method_token.lexeme, arg)
                else:
                    break
            return expr
        if self.match(TokenType.INPUT):
            self.consume(TokenType.LEFT_PAREN, "Expected '(' after 'input'.")
            prompt = self.expression()
            self.consume(TokenType.RIGHT_PAREN, "Expected ')' after input prompt.")
            return InputExpr(prompt)
        if self.match(TokenType.LEFT_PAREN):
            expr = self.expression()
            self.consume(TokenType.RIGHT_PAREN, "Expected ')' after expression")
            return expr

        raise Exception(f"❌ Unexpected token: '{self.tokens[self.current].lexeme}' at position {self.current}")

    def match(self, *types):
        for t in types:
            if self.check(t):
                self.advance()
                return True
        return False

    def consume(self, type_, message):
        if self.check(type_):
            return self.advance()
        raise Exception(message)

    def check(self, type_):
        if self.is_at_end():
            return False
        return self.tokens[self.current].type == type_

    def advance(self):
        if not self.is_at_end():
            self.current += 1
        return self.previous()

    def previous(self):
        return self.tokens[self.current - 1]

    def is_at_end(self):
        return self.tokens[self.current].type == TokenType.EOF
