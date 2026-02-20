#!/usr/bin/env python
"""
db_init.py - Auto-creates the PostgreSQL database if it doesn't exist.
Run this before starting the Django server, or let start.sh do it automatically.
"""
import os
import sys
from pathlib import Path

# Load .env from project root
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parent / '.env')

DB_NAME = os.environ.get('DB_NAME', 'healthcare_db')
DB_USER = os.environ.get('DB_USER', 'postgres')
DB_PASSWORD = os.environ.get('DB_PASSWORD', '')
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_PORT = os.environ.get('DB_PORT', '5432')


def create_database_if_not_exists():
    try:
        import psycopg2
        from psycopg2 import sql
        from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
    except ImportError:
        print("❌ psycopg2 not installed. Run: pip install psycopg2-binary")
        sys.exit(1)

    print(f"🔌 Connecting to PostgreSQL at {DB_HOST}:{DB_PORT} as '{DB_USER}'...")

    try:
        # Connect to the default 'postgres' maintenance database first
        conn = psycopg2.connect(
            dbname='postgres',
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT,
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()

        # Check if our database already exists
        cursor.execute(
            "SELECT 1 FROM pg_database WHERE datname = %s", (DB_NAME,)
        )
        exists = cursor.fetchone()

        if exists:
            print(f"✅ Database '{DB_NAME}' already exists.")
        else:
            cursor.execute(
                sql.SQL("CREATE DATABASE {}").format(sql.Identifier(DB_NAME))
            )
            print(f"✅ Database '{DB_NAME}' created successfully.")

        cursor.close()
        conn.close()

    except psycopg2.OperationalError as e:
        print(f"\n❌ Could not connect to PostgreSQL: {e}")
        print("\n💡 Make sure PostgreSQL is running and your .env credentials are correct:")
        print(f"   DB_HOST={DB_HOST}, DB_PORT={DB_PORT}, DB_USER={DB_USER}")
        sys.exit(1)

    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    create_database_if_not_exists()
