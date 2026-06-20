"""Domain exceptions for Cortex application."""


class CortexError(Exception):
    """Base exception for Cortex application."""

    pass


class DomainError(CortexError):
    """Exception for domain logic errors."""

    pass


class ValidationError(DomainError):
    """Exception for validation errors."""

    pass


class BusinessRuleError(DomainError):
    """Exception for business rule violations."""

    pass


class InfrastructureError(CortexError):
    """Exception for infrastructure errors."""

    pass


class RepositoryError(InfrastructureError):
    """Exception for repository errors."""

    pass


class ExternalServiceError(InfrastructureError):
    """Exception for external service errors."""

    pass


class DuplicateEmailError(BusinessRuleError):
    """Exception when email already exists."""

    pass


class InvalidTimezoneError(ValidationError):
    """Exception when timezone is invalid."""

    pass