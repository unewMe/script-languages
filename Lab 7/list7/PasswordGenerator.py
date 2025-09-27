import random
from dataclasses import dataclass


class PasswordGenerator:
    """Generates random passwords of a given length and charset"""
    length: int
    count: int
    charset: str | list[str]

    def __init__(self, length: int, count: int, charset: str | list[str] = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"):
        if length < 1:
            raise ValueError("Password length must be greater than 0")
        if count < 1:
            raise ValueError("Password count must be greater than 0")
        if not isinstance(charset, str) and not all(isinstance(char, str) and len(char) == 1 for char in charset):
            raise ValueError("Charset must be a string or a list of characters")

        self.length = length
        self.count = count
        self.charset = charset

    def __iter__(self):
        return self

    def __next__(self):
        if self.count <= 0:
            raise StopIteration
        self.count -= 1
        return self._generate_password()

    def _generate_password(self):
        """Generate a single random password."""
        return ''.join(random.choices(self.charset, k=self.length))
