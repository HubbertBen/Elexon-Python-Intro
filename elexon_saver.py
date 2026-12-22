import os
import pandas as pd
from pathlib import Path

class ElexonSaver:
    def __init__(self, output_dir, request_url):
        self.output_dir = Path(output_dir if output_dir else 'Output')
        self.request_url = request_url

    def save(self, df):
        self.output_dir.mkdir(exist_ok=True, parents=True)
        filepath = self.get_filepath(df)
        df.to_csv(filepath, index=False)

    def get_filepath(self, df):
        request_type = self.request_url.replace('/', '-').upper()
        filename = request_type
        
        if 'startTime' in df.columns:
            date_series = pd.to_datetime(df['startTime']).dt.date
            min_date = str(date_series.min()).replace('-', '')
            max_date = str(date_series.max()).replace('-', '')
            filename += '-' + min_date + '-' + max_date + '.csv'
        else:
            filename += '.csv'
        filepath = self.output_dir / filename 
        return filepath
