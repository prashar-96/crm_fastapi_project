from faker import Faker
from app.database import SessionLocal
from app.models.customer import Customer

fake = Faker()

db = SessionLocal()

customers = []

for i in range(100):

    customer = Customer(
        name=fake.name(),
        email=fake.unique.email(),
        phone=fake.phone_number()
    )

    customers.append(customer)

for customer in customers:
    db.add(customer)

db.commit()

print("5000 customers inserted successfully")