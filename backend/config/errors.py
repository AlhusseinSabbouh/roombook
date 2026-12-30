from rest_framework.exceptions import APIException


class RuleBroken(APIException):
    """A rule of the building says no. The API answers 409 with the reason."""

    status_code = 409
