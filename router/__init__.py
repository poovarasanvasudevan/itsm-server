from robyn import Robyn

from router.api.users import user_api

def register_router(app: Robyn):
    app.include_router(user_api)
