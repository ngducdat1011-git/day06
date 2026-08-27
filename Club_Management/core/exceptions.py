from fastapi import HTTPException

def bad_request(message="Yêu cầu không hợp lệ"):
    raise HTTPException(
        status_code=400,
        detail={
            "error": "BAD_REQUEST",
            "message": message
        }
    )


def unauthorized(message="Chưa xác thực"):
    raise HTTPException(
        status_code=401,
        detail={
            "error": "UNAUTHORIZED",
            "message": message
        }
    )


def forbidden(message="Bạn không có quyền thực hiện thao tác này"):
    raise HTTPException(
        status_code=403,
        detail={
            "error": "FORBIDDEN",
            "message": message
        }
    )


def not_found(message="Không tìm thấy tài nguyên"):
    raise HTTPException(
        status_code=404,
        detail={
            "error": "NOT_FOUND",
            "message": message
        }
    )


def conflict(message="Dữ liệu đã tồn tại hoặc bị xung đột"):
    raise HTTPException(
        status_code=409,
        detail={
            "error": "CONFLICT",
            "message": message
        }
    )