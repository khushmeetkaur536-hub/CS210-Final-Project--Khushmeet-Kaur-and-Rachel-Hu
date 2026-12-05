import os
import pandas as pd

from src.db.load_data import connect
from src.config import processed

connect = connect()

cursor = connect.cursor()

names = ["business", "customer"]

for name in names:
    df = pd.read_csv(os.path.join(data, files[name]))

    expected_len = len(df)

    tables = [
        f"{name}_customers",
        f"{name}_behavior",
        f"{name}_outcomes",
        f"{name}_features"
    ]

    for table in tables:
        cursor.execute(f"""
            SELECT
                COUNT(*),
                COUNT(DISTINCT customer_id)
            FROM {table}
        """)
        total_count = cursor.fetchone()
        unique_count = cursor.fetchone()

        print(table)
        print("Total records:", total_count)
        print("Unique customers:", unique_count)

        assert total_count == expected_len
        assert unique_count == expected_len

cursor.close()
connect.close()

print("All quality checks passed")