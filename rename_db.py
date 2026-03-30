import sqlite3
import os

db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'db.sqlite3')

try:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Rename tables
    tables_to_rename = [
        ('core_cliente', 'legal_cliente'),
        ('core_abogado', 'legal_abogado'),
        ('core_caso', 'legal_caso'),
        ('core_documento', 'legal_documento'),
        ('core_audiencia', 'legal_audiencia'),
    ]

    for old_name, new_name in tables_to_rename:
        try:
            cursor.execute(f"ALTER TABLE {old_name} RENAME TO {new_name};")
            print(f"Renamed table {old_name} to {new_name}")
        except sqlite3.OperationalError as e:
            print(f"Skipping {old_name}: {e}")

    # Update django_migrations table
    cursor.execute("UPDATE django_migrations SET app='legal' WHERE app='core';")
    print("Updated django_migrations.")

    # Update django_content_type table
    cursor.execute("UPDATE django_content_type SET app_label='legal' WHERE app_label='core';")
    print("Updated django_content_type.")

    conn.commit()
    print("Database renaming complete.")

except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals():
        conn.close()
