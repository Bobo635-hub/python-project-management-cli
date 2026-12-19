
class Person:
    """Represent a person in the project management system."""

    def __init__(self, name, email):
        """Initialize a person with a name and email address."""
        self.name = name
        self.email = email

    @property
    def name(self):
        """Return the person's name."""
        return self._name

    @name.setter
    def name(self, value):
        """Set the person's name after validation."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self):
        """Return the person's email address."""
        return self._email

    @email.setter
    def email(self, value):
        """Set the person's email address after validation."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Email cannot be empty.")
        self._email = value.strip()

    def __str__(self):
        """Return a readable representation of the person."""
        return f"{self.name} ({self.email})"

    def __repr__(self):
        """Return an unambiguous representation of the person."""
        return f"Person(name={self.name!r}, email={self.email!r})"
