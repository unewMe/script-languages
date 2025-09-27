from dataclasses import dataclass
from datetime import datetime
import re

@dataclass
class SSHUser:
    """A class representing a user that has attempted to log in via SSH."""

    username: str
    last_login: datetime
    user_pattern = r"^[a-zA-Z][a-zA-Z0-9_]{4,14}$"

    def validate(self) -> bool:
        """Method to validate the username."""
        return re.match(self.user_pattern, self.username) is not None
        