"""
Fractal Specifications is an implementation of the specification pattern
for building SOLID logic for your Python applications.

This module provides the core Specification class and common implementations
for building composable business rules.
"""

from fractal_specifications.generic.collections import (
    AndSpecification,
    CollectionSpecification,
    OrSpecification,
)
from fractal_specifications.generic.operators import (
    ContainsSpecification,
    EqualsSpecification,
    FieldValueSpecification,
    GreaterThanEqualSpecification,
    GreaterThanSpecification,
    InSpecification,
    IsNoneSpecification,
    LessThanEqualSpecification,
    LessThanSpecification,
    NotEqualsSpecification,
    NotSpecification,
    RegexStringMatchSpecification,
)
from fractal_specifications.generic.specification import (
    EmptySpecification,
    Specification,
)

__version__ = "3.4.1"

__all__ = [
    # Base classes
    "Specification",
    "EmptySpecification",
    # Collection specifications
    "CollectionSpecification",
    "AndSpecification",
    "OrSpecification",
    # Operator specifications
    "NotSpecification",
    "FieldValueSpecification",
    "InSpecification",
    "EqualsSpecification",
    "NotEqualsSpecification",
    "LessThanSpecification",
    "LessThanEqualSpecification",
    "GreaterThanSpecification",
    "GreaterThanEqualSpecification",
    "ContainsSpecification",
    "RegexStringMatchSpecification",
    "IsNoneSpecification",
]
