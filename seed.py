"""
Populate ims database with fake data using the SQLAlchemy ORM.
"""

import random
from faker import Faker
from twitter.src.models import (
    db,
    Category,
    Supplier,
    Product,
    Customer,
    Order,
    OrderProduct,
    Purchase,
    PurchaseProduct
)
from twitter.src import create_app
#from myapp import create_app   # <-- adjust if your Flask app entrypoint is different

CATEGORY_COUNT = 5
SUPPLIER_COUNT = 10
PRODUCT_COUNT = 30
CUSTOMER_COUNT = 20
ORDER_COUNT = 40
PURCHASE_COUNT = 15


def truncate_tables():
    """Delete all rows from database tables (respect foreign key order)."""
    PurchaseProduct.query.delete()
    Purchase.query.delete()
    OrderProduct.query.delete()
    Order.query.delete()
    Product.query.delete()
    Category.query.delete()
    Supplier.query.delete()
    Customer.query.delete()
    db.session.commit()


def main():
    """Main driver function"""
    app = create_app()
    app.app_context().push()
    truncate_tables()
    fake = Faker()

    # ----------------------------
    # Categories
    # ----------------------------
    categories = []
    for _ in range(CATEGORY_COUNT):
        c = Category(
            category_name=fake.unique.word().capitalize(),
            description=fake.sentence(),
        )
        db.session.add(c)
        categories.append(c)
    db.session.commit()

    # ----------------------------
    # Suppliers
    # ----------------------------
    suppliers = []
    for _ in range(SUPPLIER_COUNT):
        s = Supplier(
            supplier_name=fake.company(),
            phone=fake.phone_number(),
            email=fake.unique.company_email(),
            address=fake.address(),
        )
        db.session.add(s)
        suppliers.append(s)
    db.session.commit()

    # ----------------------------
    # Products
    # ----------------------------
    products = []
    for _ in range(PRODUCT_COUNT):
        p = Product(
            product_name=fake.word().capitalize(),
            description=fake.sentence(),
            price=round(random.uniform(5, 500), 2),
            reorder_level=random.randint(1, 10),
            quantity_in_stock=random.randint(0, 100),
            category_id=random.choice(categories).category_id,
            supplier_id=random.choice(suppliers).supplier_id,
        )
        db.session.add(p)
        products.append(p)
    db.session.commit()

    # ----------------------------
    # Customers
    # ----------------------------
    customers = []
    for _ in range(CUSTOMER_COUNT):
        cust = Customer(
            customer_name=fake.name(),
            phone=fake.phone_number(),
            email=fake.unique.email(),
            address=fake.address(),
        )
        db.session.add(cust)
        customers.append(cust)
    db.session.commit()

    # ----------------------------
    # Orders + OrderProducts
    # ----------------------------
    orders = []
    for _ in range(ORDER_COUNT):
        o = Order(
            customer_id=random.choice(customers).customer_id,
            status=random.choice(["Pending", "Shipped", "Delivered", "Cancelled"]),
        )
        db.session.add(o)
        orders.append(o)
    db.session.commit()

    # OrderProducts
    for order in orders:
        for _ in range(random.randint(1, 5)):  # 1–5 products per order
            product = random.choice(products)
            op = OrderProduct(
                order_id=order.order_id,
                product_id=product.product_id,
                quantity=random.randint(1, 5),
                discount=round(random.uniform(0, 20), 2),
                price=product.price,
            )
            db.session.add(op)
    db.session.commit()

    # ----------------------------
    # Purchases + PurchaseProducts
    # ----------------------------
    purchases = []
    for _ in range(PURCHASE_COUNT):
        pur = Purchase(
            supplier_id=random.choice(suppliers).supplier_id,
            total_amount=0,  # updated after adding products
        )
        db.session.add(pur)
        purchases.append(pur)
    db.session.commit()

    for pur in purchases:
        total_amount = 0
        for _ in range(random.randint(1, 5)):
            product = random.choice(products)
            qty = random.randint(5, 50)
            unit_cost = round(random.uniform(2, 200), 2)
            pp = PurchaseProduct(
                purchase_id=pur.purchase_id,
                product_id=product.product_id,
                quantity=qty,
                unit_cost=unit_cost,
            )
            db.session.add(pp)
            total_amount += qty * unit_cost
        pur.total_amount = round(total_amount, 2)
    db.session.commit()

    print("✅ Database seeded successfully!")


if __name__ == "__main__":
    main()


'''
import random
import string
import hashlib
import secrets
from faker import Faker
from twitter.src.models import User, Tweet, likes_table, db
from twitter.src import create_app

USER_COUNT = 50
TWEET_COUNT = 100
LIKE_COUNT = 400

assert LIKE_COUNT <= (USER_COUNT * TWEET_COUNT)


def random_passhash():
    """Get hashed and salted password of length N | 8 <= N <= 15"""
    raw = ''.join(
        random.choices(
            string.ascii_letters + string.digits + '!@#$%&', # valid pw characters
            k=random.randint(8, 15) # length of pw
        )
    )

    salt = secrets.token_hex(16)

    return hashlib.sha512((raw + salt).encode('utf-8')).hexdigest()


def truncate_tables():
    """Delete all rows from database tables"""
    db.session.execute(likes_table.delete())
    Tweet.query.delete()
    User.query.delete()
    db.session.commit()


def main():
    """Main driver function"""
    app = create_app()
    app.app_context().push()
    truncate_tables()
    fake = Faker()

    last_user = None  # save last user
    for _ in range(USER_COUNT):
        last_user = User(
            username=fake.unique.first_name().lower() + str(random.randint(1,150)),
            password=random_passhash()
        )
        db.session.add(last_user)

    # insert users
    db.session.commit()

    last_tweet = None  # save last tweet
    for _ in range(TWEET_COUNT):
        last_tweet = Tweet(
            content=fake.sentence(),
            user_id=random.randint(last_user.id - USER_COUNT + 1, last_user.id)
        )
        db.session.add(last_tweet)

    # insert tweets
    db.session.commit()

    user_tweet_pairs = set()
    while len(user_tweet_pairs) < LIKE_COUNT:

        candidate = (
            random.randint(last_user.id - USER_COUNT + 1, last_user.id),
            random.randint(last_tweet.id - TWEET_COUNT + 1, last_tweet.id)
        )

        if candidate in user_tweet_pairs:
            continue  # pairs must be unique

        user_tweet_pairs.add(candidate)

    new_likes = [{"user_id": pair[0], "tweet_id": pair[1]} for pair in list(user_tweet_pairs)]
    insert_likes_query = likes_table.insert().values(new_likes)
    db.session.execute(insert_likes_query)

    # insert likes
    db.session.commit()


# run script
main()
'''