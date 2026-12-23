from elexon_dataframe import ElexonDataFrame
from elexon_MID_dataframe import ElexonMIDDataFrame

def create_dataframe(df, request_url):
    types_dict = {
        "datasets/MID":ElexonMIDDataFrame
    }
    cleaner = types_dict.get(request_url)
    if cleaner is None:
        raise UnsupportedEndpointError(f"The endpoint {request_url} is not supported.")
    return cleaner(df)

class UnsupportedEndpointError(Exception):
    pass
