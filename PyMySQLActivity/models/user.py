class User:
    """
    Example model class for user operations.
    """

    def __init__(self, db_connection):
        self.db = db_connection

    def create_table(self):
        """
        Create users table if it doesn't exist.

        Returns:
            bool: True if successful, False otherwise
        """
        query = """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            age INT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        return self.db.execute_update(query)

    def create_user(self, name, email, age):
        """
        Create a new user.

        Args:
            name: User's name
            email: User's email
            age: User's age

        Returns:
            bool: True if successful, False otherwise
        """
        query = "INSERT INTO users (name, email, age) VALUES (%s, %s, %s)"
        return self.db.execute_update(query, (name, email, age))

    def get_user_by_id(self, user_id):
        """
        Get user by ID.

        Args:
            user_id: User ID

        Returns:
            User data or None if not found
        """
        query = "SELECT * FROM users WHERE id = %s"
        result = self.db.execute_query(query, (user_id,))
        return result[0] if result else None

    def get_all_users(self):
        """
        Get all users.

        Returns:
            List of users or None if error
        """
        query = "SELECT * FROM users ORDER BY created_at DESC"
        return self.db.execute_query(query)

    def update_user(self, user_id, name=None, email=None, age=None):
        """
        Update user information.

        Args:
            user_id: User ID
            name: New name
            email: New email
            age: New age

        Returns:
            bool: True if successful, False otherwise
        """
        updates = []
        params = []

        if name:
            updates.append("name = %s")
            params.append(name)
        if email:
            updates.append("email = %s")
            params.append(email)
        if age:
            updates.append("age = %s")
            params.append(age)

        if not updates:
            return False

        query = f"UPDATE users SET {', '.join(updates)} WHERE id = %s"
        params.append(user_id)

        return self.db.execute_update(query, tuple(params))

    def delete_user(self, user_id):
        """
        Delete user by ID.

        Args:
            user_id: User ID

        Returns:
            bool: True if successful, False otherwise
        """
        query = "DELETE FROM users WHERE id = %s"
        return self.db.execute_update(query, (user_id,))
