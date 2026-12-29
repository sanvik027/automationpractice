from faker import Faker
from utils.email_generator import generate_email

fake = Faker()

def get_user_data():
    """
    Generate a dictionary containing user data for testing purposes.
    """
    return {
        "name": fake.name(),
        "email": generate_email(),
        "password": "Test@1234",
        "day": str(fake.random_int(min=1, max=28)),
        "month": str(fake.random_int(min=1, max=12)),
        "year": str(fake.random_int(min=1970, max=2000)),
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "company": fake.company(),
        "address1": fake.street_address(),
        "address2": fake.secondary_address(),
        "country": "India",
        "state": fake.state(),
        "city": fake.city(),
        "zipcode": fake.zipcode(),
        "mobile_number": fake.phone_number()
    }