from datetime import datetime
from fastapi.encoders import jsonable_encoder


def api_response(
    status_code: int,
    message: str,
    error,
    data,
    path: str
):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": jsonable_encoder(data),
        "path": path,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }