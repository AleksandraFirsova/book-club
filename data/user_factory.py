from faker import Faker

faker = Faker()


def generate_username() -> str:
    return f"user_{faker.pystr_format('????????')}".lower()


def generate_password() -> str:
    return faker.password(length=12)
