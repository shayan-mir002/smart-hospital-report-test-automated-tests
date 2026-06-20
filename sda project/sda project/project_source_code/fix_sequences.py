from app import app
from extensions import db
from sqlalchemy import text

def fix_sequences():
    """
    Resets the PostgreSQL auto-increment sequences to the maximum ID in each table.
    This fixes 'duplicate key value violates unique constraint' errors.
    """
    tables = [
        'user',
        'laboratory',
        'test_type',
        'consultation',
        'test_request',
        'billing',
        'notification'
    ]
    
    with app.app_context():
        print("Fixing database sequences...")
        conn = db.session.connection()
        
        for table in tables:
            try:
                # Construct SQL to reset sequence
                # setval(sequence_name, max_id_in_table + 1)
                
                # Check if table exists and has rows
                check_sql = text(f'SELECT MAX(id) FROM "{table}"')
                result = conn.execute(check_sql).scalar()
                
                max_id = result if result is not None else 0
                
                print(f"Table '{table}': Max ID is {max_id}")
                
                # Update sequence
                # We use pg_get_serial_sequence to dynamicallly get the sequence name
                seq_sql = text(f"""
                    SELECT setval(pg_get_serial_sequence('"{table}"', 'id'), :new_val, false);
                """)
                # Note: :new_val is the *next* value? 
                # setval(seq, val, is_called)
                # If is_called is true, next value is val+1.
                # If is_called is false, next value is val.
                # We want next insert to be max_id + 1.
                # So setval(seq, max_id + 1, false) means next val is max_id + 1.
                
                conn.execute(seq_sql, {'new_val': max_id + 1})
                print(f"  -> Sequence updated to {max_id + 1}")
                
            except Exception as e:
                print(f"  -> Error processing table '{table}': {e}")
                # Provide a fallback for common sequence naming convention if pg_get_serial_sequence fails
                try:
                    fallback_seq = f"{table}_id_seq"
                    print(f"  -> Retrying with assumption sequence is '{fallback_seq}'...")
                    fallback_sql = text(f"SELECT setval('{fallback_seq}', :new_val, false)")
                    conn.execute(fallback_sql, {'new_val': max_id + 1})
                    print(f"  -> Fallback success.")
                except Exception as e2:
                    print(f"  -> Fallback failed: {e2}")

        db.session.commit()
        print("\n✅ Sequences fixed successfully.")

if __name__ == '__main__':
    fix_sequences()
