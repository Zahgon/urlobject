import collections
import re
import urllib

from .compat import urlparse
from .six import PY2, text_type, string_types, u


class QueryString(text_type):

    def __repr__(self):
        return u('QueryString(%r)') % (text_type(self),)

    @property
    def list(self):
        pass

    @property
    def dict(self):
        pass

    @property
    def multi_dict(self):
        pass

    def add_param(self, name, value):
        pass

    def add_params(self, *args, **kwargs):
        pass

    def del_param(self, name):
        pass

    def set_param(self, name, value):
        pass

    def set_params(self, *args, **kwargs):
        pass

    def del_params(self, params):
        pass

    def del_param_value(self, name, value):
        pass


def get_params_list(*args, **kwargs):
    """Turn dict-like arguments into an ordered list of pairs."""
    pass


def _qs_encode_py2(s):
    """Quote unicode or str using query string rules."""
    pass


def _qs_encode_py3(s):
    """Quote str or bytes using query string rules."""
    pass


def _qs_decode_py2(s):
    """Unquote unicode or str using query string rules."""
    pass


def _qs_decode_py3(s):
    """Unquote str or bytes using query string rules."""
    pass


if PY2:
    qs_encode = _qs_encode_py2
    qs_decode = _qs_decode_py2
    del _qs_encode_py3
    del _qs_decode_py3
else:
    qs_encode = _qs_encode_py3
    qs_decode = _qs_decode_py3
    del _qs_encode_py2
    del _qs_decode_py2
