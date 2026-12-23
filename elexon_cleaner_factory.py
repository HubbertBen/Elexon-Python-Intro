from elexon_cleaner import ElexonCleaner
from elexon_mid_cleaner import ElexonMIDCleaner

def create_cleaner(df, request_url):
    types_dict = {
        "datasets/MID":ElexonMIDCleaner
    }
    cleaner = types_dict.get(request_url)
    if cleaner is None:
        raise UnsupportedEndpointError(f"The endpoint {request_url} is not supported.")
    return cleaner(df)

class UnsupportedEndpointError(Exception):
    pass
