import psycopg2
import sys

# Tables identified as essential for the current system
REQUIRED_TABLES = {
    "people",
    "face_embeddings",
    "cameras",
    "alerts",
    "alert_archives",
    "alert_suppressions",
    "event_logs",
    "tracking_sessions",
    "tracking_transitions",
    "users",
    "alembic_version"  # Used for database migrations
}

def cleanup_database():
    try:
        # Database connection
        conn = psycopg2.connect("postgresql://postgres:Atul@localhost:5432/ai_surveillance")
        conn.autocommit = True
        cur = conn.cursor()
        
        # Get all tables in the public schema
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            AND table_type = 'BASE TABLE';
        """)
        
        all_tables = [row[0] for row in cur.fetchall()]
        tables_to_disable = [t for t in all_tables if t not in REQUIRED_TABLES]
        
        if not tables_to_disable:
            print("No extra tables found. Database is already clean!")
            return

        print(f"Found {len(tables_to_disable)} tables that are not part of the current system:")
        for t in tables_to_disable:
            # We rename them instead of dropping them for safety
            new_name = f"legacy_{t}"
            try:
                cur.execute(f'ALTER TABLE "{t}" RENAME TO "{new_name}";')
                print(f" - Disabled: {t} (renamed to {new_name})")
            except Exception as e:
                print(f" - Error disabling {t}: {e}")
        
        print("\nCleanup complete. All non-required tables have been prefixed with 'legacy_'.")
        print("If everything works fine, you can delete them later using DROP TABLE.")
        
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Connection Error: {e}")

if __name__ == "__main__":
    cleanup_database()
