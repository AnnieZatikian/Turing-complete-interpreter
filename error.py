# error.py
from token_def import Token

class InterpreterError(Exception):
    def __init__(self, message, token):
        super().__init__(message)
        self.token = token
