#This code basically copies the SQLite database from Docker.
#Establishes a read-only database connection.
#Executes first SQL query.
#Lists all available database tables.
#Avoids committing database files to GitHub.

import sqlite3
import subprocess
import tempfile
from pathlib import Path

TARGET_TABLES = [
    "Users",
    "Products",
    "Baskets",
    "BasketItems",
    "Cards",
    "Quantities"
]
#PRAGMA table_info identifies columns, data types and primary keys.
#PRAGMA foreign_key_list identifies declared foreign key relationships.
#SELECT COUNT(*) determines the number of existing records.
#The temporary database copy remains read-only and is automatically deleted.

with tempfile.TemporaryDirectory() as temp_dir:
    db_path = Path(temp_dir) / "juiceshop.sqlite"

    subprocess.run(
        [
            "docker",
            "cp",
            "juice-shop:/juice-shop/data/juiceshop.sqlite",
            str(db_path)
        ],
        check=True
    )

    conn = sqlite3.connect(
        f"file:{db_path}?mode=ro",
        uri=True
    )

    for table in TARGET_TABLES:
        print(f"\n{'=' * 60}")
        print(f"TABLE: {table}")
        print("=" * 60)

        print("\nColumns:")
        for column in conn.execute(
            f"PRAGMA table_info({table})"
        ):
            print(column)

        print("\nForeign keys:")
        foreign_keys = conn.execute(
            f"PRAGMA foreign_key_list({table})"
        ).fetchall()

        if foreign_keys:
            for key in foreign_keys:
                print(key)
        else:
            print("No declared foreign keys")

        count = conn.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        print(f"\nTotal records: {count}")

    conn.close()