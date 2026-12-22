from elexon_downloader import ElexonDownloader
import pandas as pd

class ElexonDataFrame:
    def __init__(self, request_url):
        self.elexon_downloader = ElexonDownloader(request_url)

    def get_dataframe(self, args = {}):
        raw_data = self.elexon_downloader.get_data(args)
        return pd.DataFrame.from_records(raw_data['data'])
