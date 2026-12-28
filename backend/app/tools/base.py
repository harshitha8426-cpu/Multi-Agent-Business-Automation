from dataclasses import dataclass
from typing import Callable, Any

@dataclass
class Tool:
    name: str
    description: str
    requires_approval: bool
    handler: Callable[[dict[str, Any]], dict[str, Any]]

    def execute(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.handler(payload)
