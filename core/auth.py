from robyn import AuthenticationHandler, Request
from robyn.robyn import Identity


class BasicAuthHandler(AuthenticationHandler):
    def authenticate(self, request: Request) -> Identity | None:
        token = self.token_getter.get_token(request)
        if token:
            return Identity(claims={'token': token})
        return None