# --- Full Updated Interpreter with List Support ---
from ast_nodes import *
from token_def import TokenType

class Interpreter:
    def __init__(self):
        self.globals = {}

    def interpret(self, statements):
        for stmt in statements:
            self.execute(stmt)

    def execute(self, stmt):
        if isinstance(stmt, ExpressionStmt):
            self.evaluate(stmt.expression)

        elif isinstance(stmt, PrintStmt):
            value = self.evaluate(stmt.expression)
            print(value)

        elif isinstance(stmt, VarStmt):
            value = self.evaluate(stmt.initializer)
            self.globals[stmt.name.lexeme] = value

        elif isinstance(stmt, Block):
            self.execute_block(stmt.statements)

        elif isinstance(stmt, IfStmt):
            if self.evaluate(stmt.condition):
                self.execute(stmt.then_branch)
            elif stmt.else_branch:
                self.execute(stmt.else_branch)

        elif isinstance(stmt, WhileStmt):
            while self.evaluate(stmt.condition):
                self.execute(stmt.body)

        else:
            raise Exception(f"Unknown statement type: {stmt}")

    def execute_block(self, statements):
        for stmt in statements:
            self.execute(stmt)

    def evaluate(self, expr):
        if isinstance(expr, Literal):
            return expr.value

        if isinstance(expr, InputExpr):
            prompt = self.evaluate(expr.prompt)
            return input(str(prompt))

        if isinstance(expr, Unary):
            right = self.evaluate(expr.operand)
            if expr.operator.type == TokenType.MINUS:
                return -right
            if expr.operator.type == TokenType.BANG:
                return not right

        if isinstance(expr, Binary):
            left = self.evaluate(expr.left)
            right = self.evaluate(expr.right)

            if expr.operator.type == TokenType.PLUS:
                if isinstance(left, str) or isinstance(right, str):
                    return str(left) + str(right)
                return left + right
            if expr.operator.type == TokenType.MINUS:
                return left - right
            if expr.operator.type == TokenType.TIMES:
                return left * right
            if expr.operator.type == TokenType.DIV:
                return left / right
            if expr.operator.type == TokenType.EQUAL_EQUAL:
                return left == right
            if expr.operator.type == TokenType.BANG_EQUAL:
                return left != right
            if expr.operator.type == TokenType.LESS:
                return left < right
            if expr.operator.type == TokenType.LESS_EQUAL:
                return left <= right
            if expr.operator.type == TokenType.GREATER:
                return left > right
            if expr.operator.type == TokenType.GREATER_EQUAL:
                return left >= right
            if expr.operator.type == TokenType.AND:
                return left and right
            if expr.operator.type == TokenType.OR:
                return left or right

        if isinstance(expr, Variable):
            name = expr.name.lexeme
            if name in self.globals:
                return self.globals[name]
            raise Exception(f"Undefined variable '{name}'")

        if isinstance(expr, Assign):
            value = self.evaluate(expr.value)
            self.globals[expr.name.lexeme] = value
            return value

        if isinstance(expr, ListLiteral):
            return [self.evaluate(e) for e in expr.elements]

        if isinstance(expr, ListAccess):
            lst = self.evaluate(expr.list_expr)
            idx = int(self.evaluate(expr.index_expr))
            if isinstance(lst, list) and 0 <= idx < len(lst):
                return lst[idx]
            raise Exception("Index out of bounds or not a list.")

        if isinstance(expr, ListMethodCall):
            lst = self.evaluate(expr.list_expr)
            arg = self.evaluate(expr.arg_expr)
            if expr.method_name == "push":
                if isinstance(lst, list):
                    lst.append(arg)
                    return None
            elif expr.method_name == "remove":
                if isinstance(lst, list) and isinstance(arg, (int, float)):
                    idx = int(arg)
                    if 0 <= idx < len(lst):
                        return lst.pop(idx)
            raise Exception(f"Unsupported list method or invalid call: {expr.method_name}")

        raise Exception(f"Unexpected expression type: {expr}")
