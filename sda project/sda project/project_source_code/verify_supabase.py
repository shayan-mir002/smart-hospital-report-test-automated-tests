import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Try loading shrms.env
loaded = load_dotenv('shrms.env')
print(f"Loaded shrms.env: {loaded}")

url = os.getenv('SUPABASE_DB_URL')
print(f"URL found: {'Yes' if url else 'No'}")

if url:
    # Mask password for display
    safe_url = url
    if ':' in url and '@' in url:
        try:
            prefix = url.split('@')[0]
            suffix = url.split('@')[1]
            parts = prefix.split(':')
            if len(parts) > 2:
                parts[2] = '****'
                safe_url = ':'.join(parts) + '@' + suffix
        except:
            pass
    print(f"Connection String: {safe_url}")

    if '[YOUR-PASSWORD]' in url or '[PASSWORD]' in url:
        print("\nWARNING: It looks like you haven't replaced the placeholder password with your actual Supabase database password.")
        print("Please edit 'shrms.env' and replace [YOUR-PASSWORD] with your real password.")

    print("\nAttempting connection to Supabase...")
    try:
        engine = create_engine(url)
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print("✅ SUCCESS: Successfully connected to the database!")
            
            # Check for tables
            result = conn.execute(text("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'"))
            tables = [row[0] for row in result]
            print(f"Found {len(tables)} tables: {', '.join(tables)}")
            
    except Exception as e:
        print(f"❌ FAILED: Could not connect to database.")
        print(f"Error details: {e}")
else:
    print("❌ FAILED: SUPABASE_DB_URL not found in environment variables.")
