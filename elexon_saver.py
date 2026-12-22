import os
import pandas as pd

class ElexonSaver:
    def __init__(self, output_dir, request_url):
        self.output_dir = output_dir if output_dir else 'Output'
        self.request_url = request_url
    
    def save(self, df):
        os.makedirs(self.output_dir, exist_ok=True)
        filepath = self.get_filepath(df)
        df.to_csv(filepath)
    
    def get_filepath(self, df):
        request_type = self.request_url.replace('/', '-').upper()
        filepath = self.output_dir + '/' + request_type
        if 'startTime' in df.columns:
            date_series = pd.to_datetime(df['startTime']).dt.date
            min_date = str(date_series.min()).replace('-', '')
            max_date = str(date_series.max()).replace('-', '')
            filepath += '-' + min_date + '-' + max_date
        return filepath + '.csv'
