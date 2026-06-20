"""
Billing & Payment Processing Component
Smart Hospital Report Test Management System (SHRTMS)

This module handles payment processing, transaction recording,
and duplicate-payment prevention for medical test billing.
"""
from datetime import datetime


class BillingComponent:
    """
    Processes payments, updates billing status, and maintains
    transaction records with integrity checks.
    Corresponds to app.process_payment and app.pay_request
    in the main application.
    """

    @staticmethod
    def process_payment(billing_record, payment_method, db_session):
        """
        Process a payment for a billing record.

        Args:
            billing_record: Billing model instance
            payment_method: string (e.g. "Credit Card", "Cash")
            db_session: SQLAlchemy database session

        Returns:
            (True, "Payment successful") on success,
            (False, error_message) on failure.
        """
        if billing_record is None:
            return False, "Billing record not found"

        if billing_record.payment_status == "Paid":
            return False, "Already paid"

        if not payment_method or not payment_method.strip():
            return False, "Payment method required"

        billing_record.payment_status = "Paid"
        billing_record.payment_method = payment_method
        billing_record.transaction_date = datetime.utcnow()
        db_session.commit()
        return True, "Payment successful"

    @staticmethod
    def create_billing_record(db_session, billing_model, test_request_id, amount):
        """
        Create a new pending billing record for a test request.
        """
        bill = billing_model(
            test_request_id=test_request_id,
            amount=amount,
            payment_status="Pending"
        )
        db_session.add(bill)
        db_session.commit()
        return bill

    @staticmethod
    def get_billing_status(billing_record):
        """Get the current payment status of a billing record."""
        if billing_record is None:
            return "Not Found"
        return billing_record.payment_status
