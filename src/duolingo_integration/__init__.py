__all__ = [
    "DuolingoWebClient",
    "DuolingoSchoolsClient",
    "DuolingoHTTPError",
]

from .duolingo_web import DuolingoWebClient
from .duolingo_schools import DuolingoSchoolsClient
from .errors import DuolingoHTTPError
