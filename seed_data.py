import random
from faker import Faker
from app.db.session import SessionLocal
from app.db.models.user import User
from app.db.models.product import Product
from app.db.models.customer import Customer
from app.db.models.inventory import Inventory
from app.db.models.sale import Sale

fake = Faker()
db = SessionLocal()

def seed_users(n=20):
    roles = ["admin", "manager", "staff"]
    users = []
    for _ in range(n):
        users.append(User(
            email=fake.unique.email(),
            hashed_password="$2b$12$dummyhashedpassword",
            full_name=fake.name(),
            role=random.choice(roles),
            is_active=True
        ))
    db.add_all(users)
    db.commit()

def seed_customers(n=100):
    customers = []
    for _ in range(n):
        customers.append(Customer(
            name=fake.name(),
            email=fake.email(),
            phone=fake.phone_number()
        ))
    db.add_all(customers)
    db.commit()

def seed_products(n=50):
    products = []
    for _ in range(n):
        products.append(Product(
            name=fake.unique.word().title(),
            category=random.choice(["Grocery", "Electronics", "Clothing", "Home", "Toys"]),
            price=round(random.uniform(5, 500), 2)
        ))
    db.add_all(products)
    db.commit()

def seed_inventory():
    products = db.query(Product).all()
    inventory_items = []
    for p in products:
        inventory_items.append(Inventory(
            product_id=p.id,
            stock=random.randint(0, 200),
            low_stock_threshold=10
        ))
    db.add_all(inventory_items)
    db.commit()

def seed_sales(n=500):
    products = db.query(Product).all()
    customers = db.query(Customer).all()

    sales = []
    for _ in range(n):
        product = random.choice(products)
        customer = random.choice(customers)
        qty = random.randint(1, 5)

        sales.append(Sale(
            product_id=product.id,
            customer_id=customer.id,
            quantity=qty,
            total_amount=round(qty * product.price, 2)
        ))

    db.add_all(sales)
    db.commit()

if __name__ == "__main__":
    print("Seeding users...")
    seed_users(10)

    print("Seeding customers...")
    seed_customers(100)

    print("Seeding products...")
    seed_products(50)

    print("Seeding inventory...")
    seed_inventory()

    print("Seeding sales...")
    seed_sales(1000)

    print("✅ Database seeding completed!")
