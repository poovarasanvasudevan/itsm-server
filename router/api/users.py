from robyn import Request
from core.route import get_subrouter

user_api = get_subrouter(prefix="users", tags=["Users"])

@user_api.post('/')
async def user_post(request: Request):
    pass