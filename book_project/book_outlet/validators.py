from django.core.exceptions import ValidationError

def validate_capitalized(value):
    """The value must start with a capital letter, e.g. 'Rowling', not 'rowling'."""
    if not value or not value[0].isupper():
        raise ValidationError(
            '"%(value)s" must start with a capital letter.',
            params={'value': value},
)