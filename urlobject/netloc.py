from .compat import urlparse
from .six import text_type, u


class Netloc(text_type):

    """
    A netloc string (``username:password@hostname:port``).

    Contains methods for accessing and (non-destructively) modifying those four
    components of the netloc. All methods return new instances.
    """

    def __repr__(self):
        return u('Netloc(%r)') % (text_type(self),)

    @classmethod
    def __unsplit(cls, username, password, hostname, port):
        """Put together a :class:`Netloc` from its constituent parts."""
        pass

    @property
    def username(self):
        """The username portion of this netloc, or ``None``."""
        pass

    def with_username(self, username):
        """Replace or add a username to this netloc."""
        pass

    def without_username(self):
        """Remove any username (and password) from this netloc."""
        pass

    @property
    def password(self):
        """The password portion of this netloc, or ``None``."""
        pass

    def with_password(self, password):

        """
        Replace or add a password to this netloc.

        Raises a ``ValueError`` if you attempt to add a password to a netloc
        with no username.
        """
        pass

    def without_password(self):
        """Remove any password from this netloc."""
        pass

    @property
    def auth(self):
        """The username and password of this netloc as a 2-tuple."""
        pass

    def with_auth(self, username, *password):
        """Replace or add a username and password in one method call."""
        pass

    def without_auth(self):
        pass

    @property
    def hostname(self):
        """The hostname portion of this netloc."""
        pass

    def with_hostname(self, hostname):
        """Replace the hostname on this netloc."""
        pass

    @property
    def port(self):
        """The port number on this netloc (as an ``int``), or ``None``."""
        pass

    def with_port(self, port):
        """Replace or add a port number to this netloc."""
        pass

    def without_port(self):
        """Remove any port number from this netloc."""
        pass

    @property
    def __urlsplit(self):
        pass

    def __replace(self, **params):
        """Replace any number of components on this netloc."""
        pass
