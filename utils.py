import re

def validate_email(email):
    """Simple regex for email validation."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate phone number (basic: 10+ digits)."""
    clean_phone = re.sub(r'\D', '', phone)
    return len(clean_phone) >= 10

def validate_experience(exp):
    """Check if experience is a numeric value."""
    try:
        float(exp)
        return True
    except ValueError:
        return False
