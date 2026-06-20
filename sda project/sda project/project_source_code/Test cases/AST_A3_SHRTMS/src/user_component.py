"""
User Registration & Password Security Component
Smart Hospital Report Test Management System (SHRTMS)

This module handles user registration, role assignment,
and secure password storage using Werkzeug hashing.
"""
from werkzeug.security import generate_password_hash, check_password_hash


class UserComponent:
    """
    Handles user creation, authentication, and role management.
    Corresponds to models.User in the main application.
    """

    @staticmethod
    def create_user(db_session, user_model, username, password, role, age=None, gender=None):
        """
        Register a new user with hashed password.

        Returns: (user, None) on success, (None, error_msg) on failure.
        """
        existing = user_model.query.filter_by(username=username).first()
        if existing:
            return None, "Username already exists"

        hashed = generate_password_hash(password)
        new_user = user_model(
            username=username,
            password=hashed,
            role=role,
            age=age,
            gender=gender
        )
        db_session.add(new_user)
        db_session.commit()
        return new_user, None

    @staticmethod
    def verify_password(stored_password, provided_password):
        """
        Verify a password against its stored hash.
        Returns True if match, False otherwise.
        """
        return check_password_hash(stored_password, provided_password)

    @staticmethod
    def is_password_hashed(stored_password):
        """
        Check if a password is stored in hashed format (not plaintext).
        Supports pbkdf2, scrypt, and bcrypt hash formats.
        """
        return stored_password.startswith(("pbkdf2:", "scrypt:", "$2b$", "$2a$"))

    @staticmethod
    def get_user_by_username(db_session, user_model, username):
        """Retrieve a user by username."""
        return user_model.query.filter_by(username=username).first()
