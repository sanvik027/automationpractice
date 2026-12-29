import uuid

def generate_email():
    """
    Generate a unique email address using UUID.
    """
    unique_id = uuid.uuid4().hex[:8]
    return f"test_user_{unique_id}@yopmail.com"
