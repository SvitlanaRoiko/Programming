def fake_person():
    from faker import Faker
    fake = Faker()
    return f"Ім'я: {fake.name()}, адреса: {fake.address()}"