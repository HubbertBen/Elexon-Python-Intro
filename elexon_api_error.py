from http import HTTPStatus

retry_codes = [HTTPStatus.TOO_MANY_REQUESTS, HTTPStatus.INTERNAL_SERVER_ERROR]

def create_error_message(status_code, retries):
    retry_message = f"Retried {retries} times, but each failed. Met with {status_code} the final time."
    status_code_to_error_message_dict = {
        HTTPStatus.BAD_REQUEST: "HTTP Request returned Error with query parameters.",
        HTTPStatus.TOO_MANY_REQUESTS: retry_message,
        HTTPStatus.INTERNAL_SERVER_ERROR: retry_message
    }
    return status_code_to_error_message_dict.get(status_code, f"HTTP request failed, code {status_code}.")

class ElexonAPIError(Exception):
    pass
