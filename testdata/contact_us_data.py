from faker import Faker
fake = Faker()
def get_contact_us_data():

    return {
        "name": fake.name(),
        "email": fake.email(),
        "subject": fake.sentence(nb_words=4),
        "message": fake.paragraph(nb_sentences=3)
    }