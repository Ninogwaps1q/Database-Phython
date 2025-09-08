from models.user import User
from utils.dbconnection import DatabaseConnection


def main():
    """
    Example usage of the MySQL OOP connection with PyMySQL.
    """

    # Database configuration
    db_config = {
        'host': 'localhost',
        'database': 'Manabat_Nino_pymysql',
        'user': 'root',
        'password': '1234',
        'port': 3306
    }

    try:
        with DatabaseConnection(**db_config) as db:
            user_model = User(db)

            # Create table
            user_model.create_table()

            # Create users
            user_model.create_user("John Doe", "john@example.com", 30)
            user_model.create_user("Jane Smith", "jane@example.com", 25)

            # Get all users
            users = user_model.get_all_users()
            if users:
                print("All users:")
                for user in users:
                    print(f"  {user['id']}: {user['name']} - {user['email']}")

            # Get specific user
            user = user_model.get_user_by_id(1)
            if user:
                print(f"\nUser 1: {user}")

            # Update user
            user_model.update_user(1, name="John Updated", age=31)

            # Get updated user
            updated_user = user_model.get_user_by_id(1)
            if updated_user:
                print(f"\nUpdated user: {updated_user}")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()