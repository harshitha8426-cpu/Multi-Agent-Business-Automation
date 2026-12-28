class ToolExecutionError(Exception):
    """Raised when a registered business tool cannot complete an operation."""
class ApprovalRequired(Exception):
    """Raised when an operation needs human approval."""
