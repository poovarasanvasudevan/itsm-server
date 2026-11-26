import logging
from os import getenv

from dotenv import load_dotenv
from robyn import Robyn
from robyn.authentication import BearerGetter

from core.auth import BasicAuthHandler
from router import register_router

app = Robyn(__file__)
app.inject_global(logger = logging.getLogger(__name__))
app.configure_authentication(BasicAuthHandler(token_getter=BearerGetter()))

register_router(app)

if __name__ == '__main__':
    load_dotenv()
    app.start(
        port=getenv("PORT", 8080),
        client_timeout=getenv("CLIENT_TIMEOUT", 60),
        keep_alive_timeout=getenv("KEEP_ALIVE_TIMEOUT", 60),
    )