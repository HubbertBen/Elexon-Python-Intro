from abc import ABC, abstractmethod
from elexon_MID_dataframe import ElexonMIDDataFrame

class ElexonDataFrame(ABC):
    def __init__(self, df):
        self.df = df

    @abstractmethod
    def clean():
        pass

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