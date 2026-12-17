from http import HTTPStatus

retry_codes = [HTTPStatus.TOO_MANY_REQUESTS, HTTPStatus.INTERNAL_SERVER_ERROR]

def create_error_message(status_code, retries):
    status_code_to_error_message_dict = {
        HTTPStatus.BAD_REQUEST: "HTTP Request returned Error with query parameters.",
        HTTPStatus.TOO_MANY_REQUESTS: f"Retried {retries} times, but each failed. Met with {status_code} the final time.",
        HTTPStatus.INTERNAL_SERVER_ERROR: f"Retried {retries} times, but each failed. Met with {status_code} the final time."
    }
    return status_code_to_error_message_dict.get(status_code, default="HTTP request failed.")

class ElexonAPIError(Exception):
    pass
