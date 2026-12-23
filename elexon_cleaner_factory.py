from elexon_mid_cleaner import ElexonMIDCleaner

def create_cleaner(request_url):
    types_dict = {
        "datasets/MID":ElexonMIDCleaner
    }
    cleaner_class = types_dict.get(request_url)
    if cleaner_class is None:
        raise UnsupportedEndpointError(f"The endpoint {request_url} is not supported.")
    return cleaner_class()

class UnsupportedEndpointError(Exception):
    pass
