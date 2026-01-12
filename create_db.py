from app.db.base import Base
from app.db.session import engine
from app.db.models import user, product, customer, sale, inventory  # import models

Base.metadata.create_all(bind=engine)
print("Tables created successfully!")
