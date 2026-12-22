from elexon_dataframe import ElexonDataFrame
import pandas as pd

class ElexonMIDDataFrame(ElexonDataFrame):
    def __init__(self):
        super().__init__('datasets/MID')
    
    def get_dataframe(self, args):
        base_df = super().get_dataframe(args)
        unduplicated_df = self.remove_duplicates(base_df)
        indexed_df = self.fix_index(unduplicated_df)
        return indexed_df

    def remove_duplicates(self, df):
        df = df[df['volume'] != 0]
        if df.duplicated(subset=['startTime']).any():
            raise Exception("We see duplicate startTimes, where we shouldn't.")
        return df
    
    def fix_index(self, df):
        df['startTime'] = pd.to_datetime(df['startTime'])
        df['settlementDate'] = pd.to_datetime(df['settlementDate']).dt.date
        return df.set_index('startTime').sort_index()
