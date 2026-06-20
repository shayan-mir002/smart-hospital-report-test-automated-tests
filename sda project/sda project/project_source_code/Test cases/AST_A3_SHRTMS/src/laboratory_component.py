"""
Laboratory Load Balancing Component
Smart Hospital Report Test Management System (SHRTMS)

This module handles intelligent laboratory assignment
using a load balancing algorithm that selects the
least-loaded available laboratory for each test request.
"""


class LaboratoryComponent:
    """
    Assigns test requests to laboratories based on
    current load, capacity, and availability.
    Corresponds to app.assign_lab_to_request in the
    main application.
    """

    @staticmethod
    def get_available_labs(laboratories):
        """
        Filter laboratories to only those with available capacity.

        Returns: list of labs where current_load < capacity
        """
        return [
            lab for lab in laboratories
            if lab.current_load < lab.capacity
        ]

    @staticmethod
    def get_least_loaded_lab(laboratories):
        """
        Select the laboratory with the lowest current load
        from those with available capacity.

        Args:
            laboratories: list of all Laboratory objects

        Returns:
            (laboratory, None) on success,
            (None, "No lab available") if none found.
        """
        available = LaboratoryComponent.get_available_labs(laboratories)
        if not available:
            return None, "No lab available"
        chosen = min(available, key=lambda lab: lab.current_load)
        return chosen, None

    @staticmethod
    def assign_lab(test_request, laboratories, db_session):
        """
        Assign the least-loaded available lab to a test request.

        Updates test_request.laboratory_id and increments
        the chosen lab's current_load.

        Returns:
            (True, lab_name) on success,
            (False, error_message) on failure.
        """
        if test_request is None:
            return False, "Request not found"

        chosen, error = LaboratoryComponent.get_least_loaded_lab(laboratories)
        if error:
            return False, error

        test_request.laboratory_id = chosen.id
        chosen.current_load += 1
        db_session.commit()
        return True, chosen.name

    @staticmethod
    def is_lab_full(lab):
        """Check if a laboratory has reached its capacity."""
        return lab.current_load >= lab.capacity

    @staticmethod
    def get_load_percentage(lab):
        """
        Calculate the current load as a percentage of capacity.
        Returns 0 if capacity is 0 to avoid division by zero.
        """
        if lab.capacity == 0:
            return 0.0
        return round((lab.current_load / lab.capacity) * 100, 1)
