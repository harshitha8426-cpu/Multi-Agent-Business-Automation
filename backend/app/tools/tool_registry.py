from app.tools.base import Tool
from app.tools.crm_tool import validate_customer, create_customer
from app.tools.email_tool import prepare_email, send_email
from app.tools.calendar_tool import schedule_meeting

TOOL_REGISTRY = {
    "validate_customer": Tool("validate_customer", "Validate customer fields", False, validate_customer),
    "create_customer": Tool("create_customer", "Create CRM customer (mock)", True, create_customer),
    "prepare_email": Tool("prepare_email", "Prepare email draft", False, prepare_email),
    "send_email": Tool("send_email", "Send email (mock)", True, send_email),
    "schedule_meeting": Tool("schedule_meeting", "Schedule meeting (mock)", True, schedule_meeting),
}
