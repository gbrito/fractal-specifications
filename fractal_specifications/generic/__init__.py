"""Generic specification implementations.

This module provides the core specification classes that can be used
with any Python application regardless of the backend.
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
