"""
TestType Availability & Cost Calculation Component
Smart Hospital Report Test Management System (SHRTMS)

This module handles diagnostic test availability checks
and automatic billing cost calculation.
"""


class TestTypeComponent:
    """
    Validates test type availability and calculates total
    cost for one or more selected diagnostic tests.
    Corresponds to app.check_test_availability and
    app.calculate_total_cost in the main application.
    """

    @staticmethod
    def check_availability(test_type):
        """
        Check if a test type exists and is currently available.

        Returns: (True, "Available") if available,
                 (False, error_message) otherwise.
        """
        if test_type is None:
            return False, "Test type not found"
        if not test_type.available:
            return False, f"{test_type.name} is currently unavailable"
        return True, "Available"

    @staticmethod
    def calculate_total_cost(test_types):
        """
        Sum the costs of multiple test types.

        Args:
            test_types: list of test type objects with .cost attribute

        Returns: total cost rounded to 2 decimal places
        """
        total = sum(t.cost for t in test_types if t is not None)
        return round(total, 2)

    @staticmethod
    def get_available_tests(test_types):
        """Filter list of test types to only available ones."""
        return [t for t in test_types if t is not None and t.available]

    @staticmethod
    def get_unavailable_tests(test_types):
        """Filter list of test types to only unavailable ones."""
        return [t for t in test_types if t is not None and not t.available]
