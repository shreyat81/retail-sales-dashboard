from init_db import DatabaseInitializer


def main():
    """Reset database - WARNING: This will delete all data!"""
    print("=" * 60)
    print("WARNING: This will delete all existing data!")
    print("=" * 60)
    
    response = input("\nAre you sure you want to reset the database? (yes/no): ")
    
    if response.lower() == 'yes':
        db_init = DatabaseInitializer()
        print("\nResetting database...")
        success = db_init.reset_database()
        
        if success:
            print("\n✓ Database reset complete!")
        else:
            print("\n✗ Database reset failed!")
    else:
        print("\n✓ Reset cancelled.")


if __name__ == "__main__":
    main()
