
class Expression:
    pass

class Statement:
    pass

# ---- Expressions ----

class Binary(Expression):
    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right
    def __str__(self):
        return f"({self.operator.lexeme} {self.left} {self.right})"

class Unary(Expression):
    def __init__(self, operator, operand):
        self.operator = operator
        self.operand = operand
    def __str__(self):
        return f"({self.operator.lexeme} {self.operand})"

class Literal(Expression):
    def __init__(self, value):
        self.value = value
    def __str__(self):
        return str(self.value)

class Variable(Expression):
    def __init__(self, name):
        self.name = name
    def __str__(self):
        return str(self.name.lexeme)

class Assign(Expression):
    def __init__(self, name, value):
        self.name = name
        self.value = value
    def __str__(self):
        return f"(= {self.name.lexeme} {self.value})"

class InputExpr(Expression):
    def __init__(self, prompt):
        self.prompt = prompt
    def __str__(self):
        return f"(input {self.prompt})"

class ListLiteral(Expression):
    def __init__(self, elements):
        self.elements = elements
    def __str__(self):
        return f"[{', '.join(map(str, self.elements))}]"

class ListAccess(Expression):
    def __init__(self, list_expr, index_expr):
        self.list_expr = list_expr
        self.index_expr = index_expr
    def __str__(self):
        return f"{self.list_expr}[{self.index_expr}]"

class ListMethodCall(Expression):
    def __init__(self, list_expr, method_name, arg_expr):
        self.list_expr = list_expr
        self.method_name = method_name
        self.arg_expr = arg_expr
    def __str__(self):
        return f"{self.list_expr}.{self.method_name}({self.arg_expr})"

# ---- Statements ----

class ExpressionStmt(Statement):
    def __init__(self, expression):
        self.expression = expression
    def __str__(self):
        return f"(expr {self.expression})"

class PrintStmt(Statement):
    def __init__(self, expression):
        self.expression = expression
    def __str__(self):
        return f"(print {self.expression})"

class VarStmt(Statement):
    def __init__(self, name, initializer):
        self.name = name
        self.initializer = initializer
    def __str__(self):
        return f"(var {self.name.lexeme} = {self.initializer})"

class Block(Statement):
    def __init__(self, statements):
        self.statements = statements
    def __str__(self):
        return "{ " + " ".join(str(stmt) for stmt in self.statements) + " }"

class IfStmt(Statement):
    def __init__(self, condition, then_branch, else_branch=None):
        self.condition = condition
        self.then_branch = then_branch
        self.else_branch = else_branch
    def __str__(self):
        result = f"(if {self.condition} {self.then_branch}"
        if self.else_branch:
            result += f" else {self.else_branch}"
        result += ")"
        return result

class WhileStmt(Statement):
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body
    def __str__(self):
        return f"(while {self.condition} {self.body})"
