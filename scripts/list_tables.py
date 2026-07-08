import psycopg2
import sys

def list_tables():
    try:
        # Using the credentials found in previous audit sessions
        conn = psycopg2.connect("postgresql://postgres:Atul@localhost:5432/ai_surveillance")
        cur = conn.cursor()
        
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            ORDER BY table_name;
        """)
        
        tables = [row[0] for row in cur.fetchall()]
        
        print("--- CURRENT TABLES IN DATABASE ---")
        for t in tables:
            print(f"- {t}")
        
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    list_tables()
