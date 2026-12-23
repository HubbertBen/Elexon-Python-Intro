from cleaner import Cleaner
import pandas as pd

class MIDCleaner(Cleaner):
    def clean(self, df):
        unduplicated_df = self.remove_duplicates(df)
        indexed_df = self.fix_datetimes(unduplicated_df)
        return indexed_df.sort_values('startTime').reset_index(drop=True)
    
    def remove_duplicates(self, df):
        df = df[df['volume'] != 0]
        if df.duplicated(subset=['startTime']).any():
            # TODO: what if both dataProviders have non-zero volume?
            raise ValueError("We see duplicate startTimes, where we shouldn't.")
        return df

    def fix_datetimes(self, df):
        df['startTime'] = pd.to_datetime(df['startTime'])
        df['settlementDate'] = pd.to_datetime(df['settlementDate']).dt.date
        return df
