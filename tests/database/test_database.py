import os
import sqlite3
import subprocess
import tempfile
import uuid
from contextlib import contextmanager, closing
from pathlib import Path

import pytest
import requests


BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")
CONTAINER_NAME = os.getenv("JUICE_SHOP_CONTAINER", "juice-shop")
DATABASE_PATH = "/juice-shop/data/juiceshop.sqlite"
PASSWORD = "StrongPassword123!"


# Execute read-only SQL queries on a fresh database snapshot
@contextmanager
def database_connection():
    with tempfile.TemporaryDirectory() as temp_dir:
        db_path = Path(temp_dir) / "juiceshop.sqlite"

        subprocess.run(
            [
                "docker",
                "cp",
                f"{CONTAINER_NAME}:{DATABASE_PATH}",
                str(db_path)
            ],
            check=True,
            capture_output=True,
            text=True
        )

        with closing(sqlite3.connect(
            f"file:{db_path}?mode=ro",
            uri=True
        )) as conn:
            conn.row_factory = sqlite3.Row
            yield conn


# Generate unique registration data
def registration_payload():
    return {
        "email": f"dbtest-{uuid.uuid4().hex}@example.com",
        "password": PASSWORD,
        "passwordRepeat": PASSWORD,
        "securityQuestion": {
            "id": 1,
            "question": "Your eldest siblings middle name?"
        },
        "securityAnswer": "testanswer"
    }


# Register a new user
def register_user():
    payload = registration_payload()

    response = requests.post(
        f"{BASE_URL}/api/Users",
        json=payload,
        timeout=15
    )

    assert response.status_code == 201
    assert response.json()["status"] == "success"

    user_id = response.json()["data"]["id"]

    return user_id, payload


# Authenticate a registered user
def login_user(email):
    response = requests.post(
        f"{BASE_URL}/rest/user/login",
        json={
            "email": email,
            "password": PASSWORD
        },
        timeout=15
    )

    assert response.status_code == 200

    authentication = response.json()["authentication"]

    headers = {
        "Authorization": f"Bearer {authentication['token']}",
        "Content-Type": "application/json"
    }

    return headers, authentication["bid"]


# DB-01: User registration and database persistence
def test_db01_user_registration_persistence():
    user_id, payload = register_user()

    with database_connection() as conn:
        user = conn.execute(
            """
            SELECT id, email, role, isActive
            FROM Users
            WHERE id = ?
            """,
            (user_id,)
        ).fetchone()

        assert user is not None
        assert user["id"] == user_id
        assert user["email"] == payload["email"]
        assert user["role"] == "customer"
        assert user["isActive"] == 1


# DB-02: Product API-to-database consistency
def test_db02_product_api_database_consistency():
    response = requests.get(
        f"{BASE_URL}/api/Products",
        timeout=15
    )

    assert response.status_code == 200
    assert response.json()["status"] == "success"

    products = response.json()["data"]
    assert len(products) > 0

    with database_connection() as conn:
        for product in products:
            db_product = conn.execute(
                """
                SELECT id, name, price
                FROM Products
                WHERE id = ?
                """,
                (product["id"],)
            ).fetchone()

            assert db_product is not None
            assert db_product["name"] == product["name"]
            assert float(db_product["price"]) == pytest.approx(
                float(product["price"])
            )


# DB-03: Basket persistence and user-product relationship
def test_db03_basket_data_persistence():
    user_id, payload = register_user()

    headers, basket_id = login_user(payload["email"])

    response = requests.post(
        f"{BASE_URL}/api/BasketItems",
        json={
            "ProductId": 1,
            "BasketId": basket_id,
            "quantity": 1
        },
        headers=headers,
        timeout=15
    )

    assert response.status_code == 200
    assert response.json()["status"] == "success"

    with database_connection() as conn:
        basket_item = conn.execute(
            """
            SELECT
                b.UserId,
                bi.BasketId,
                bi.ProductId,
                bi.quantity
            FROM BasketItems bi
            INNER JOIN Baskets b
                ON bi.BasketId = b.id
            INNER JOIN Products p
                ON bi.ProductId = p.id
            WHERE bi.BasketId = ?
                AND bi.ProductId = ?
            """,
            (basket_id, 1)
        ).fetchone()

        assert basket_item is not None
        assert basket_item["UserId"] == user_id
        assert basket_item["BasketId"] == basket_id
        assert basket_item["ProductId"] == 1
        assert basket_item["quantity"] == 1


# DB-04: Payment card persistence and user association
def test_db04_payment_card_persistence():
    user_id, payload = register_user()

    headers, _ = login_user(payload["email"])

    card_payload = {
        "fullName": "Database Test User",
        "cardNum": 4111111111111111,
        "expMonth": 12,
        "expYear": 2099
    }

    response = requests.post(
        f"{BASE_URL}/api/Cards",
        json=card_payload,
        headers=headers,
        timeout=15
    )

    assert response.status_code == 201
    assert response.json()["status"] == "success"

    card_id = response.json()["data"]["id"]

    with database_connection() as conn:
        card = conn.execute(
            """
            SELECT
                c.id,
                c.UserId,
                c.fullName,
                c.expMonth,
                c.expYear,
                u.email
            FROM Cards c
            INNER JOIN Users u
                ON c.UserId = u.id
            WHERE c.id = ?
            """,
            (card_id,)
        ).fetchone()

        assert card is not None
        assert card["UserId"] == user_id
        assert card["email"] == payload["email"]
        assert card["fullName"] == card_payload["fullName"]
        assert card["expMonth"] == card_payload["expMonth"]
        assert card["expYear"] == card_payload["expYear"]


# DB-05: Duplicate email validation
def test_db05_duplicate_email_validation():
    user_id, payload = register_user()

    response = requests.post(
        f"{BASE_URL}/api/Users",
        json=payload,
        timeout=15
    )

    with database_connection() as conn:
        result = conn.execute(
            """
            SELECT COUNT(*) AS user_count
            FROM Users
            WHERE email = ?
            """,
            (payload["email"],)
        ).fetchone()

        original_user = conn.execute(
            """
            SELECT id
            FROM Users
            WHERE email = ?
            """,
            (payload["email"],)
        ).fetchone()

        assert result["user_count"] == 1
        assert original_user is not None
        assert original_user["id"] == user_id

    assert 400 <= response.status_code < 500


# DB-06: Relational data integrity using SQL JOINs
def test_db06_relational_data_integrity():
    integrity_queries = {
        "Baskets to Users": """
            SELECT COUNT(*)
            FROM Baskets b
            LEFT JOIN Users u ON b.UserId = u.id
            WHERE b.UserId IS NOT NULL AND u.id IS NULL
        """,

        "BasketItems to Baskets": """
            SELECT COUNT(*)
            FROM BasketItems bi
            LEFT JOIN Baskets b ON bi.BasketId = b.id
            WHERE bi.BasketId IS NOT NULL AND b.id IS NULL
        """,

        "BasketItems to Products": """
            SELECT COUNT(*)
            FROM BasketItems bi
            LEFT JOIN Products p ON bi.ProductId = p.id
            WHERE bi.ProductId IS NOT NULL AND p.id IS NULL
        """,

        "Cards to Users": """
            SELECT COUNT(*)
            FROM Cards c
            LEFT JOIN Users u ON c.UserId = u.id
            WHERE c.UserId IS NOT NULL AND u.id IS NULL
        """,

        "Quantities to Products": """
            SELECT COUNT(*)
            FROM Quantities q
            LEFT JOIN Products p ON q.ProductId = p.id
            WHERE q.ProductId IS NOT NULL AND p.id IS NULL
        """
    }

    with database_connection() as conn:
        for relationship, query in integrity_queries.items():
            orphan_count = conn.execute(query).fetchone()[0]

            assert orphan_count == 0, (
                f"{relationship}: "
                f"{orphan_count} orphaned records found"
            )