from robyn import SubRouter

def get_subrouter(prefix: str, tags: list[str]):
    return SubRouter(prefix=f"/api/v1.{prefix}", tags=tags)