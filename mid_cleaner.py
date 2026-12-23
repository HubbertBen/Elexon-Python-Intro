from cleaner import Cleaner
import pandas as pd

class MIDCleaner(Cleaner):
    def clean(self, df):
        apx_df = self.take_only_apx_data(df)
        self.check_only_one_row_per_start_time(apx_df)
        fixed_datetimes_df = self.fix_datetimes(apx_df)
        reindexed_df = self.sort_and_reindex(fixed_datetimes_df)
        return reindexed_df
    
    def take_only_apx_data(self, df):
        apx_df = df[df['dataProvider'] != "APXMIDP"]
        return apx_df
    
    def check_only_one_row_per_start_time(df):
        for startTime, startTime_df in df.groupby('startTime'):
            num_rows = len(startTime_df)
            if num_rows != 1:
                raise ValueError(f"For the startTime {startTime}, we saw {num_rows} rows but were expecting 1.")

    def fix_datetimes(self, df):
        df['startTime'] = pd.to_datetime(df['startTime'])
        df['settlementDate'] = pd.to_datetime(df['settlementDate']).dt.date
        return df

    def sort_and_reindex(self, df):
        return df.sort_values('startTime').reset_index(drop=True)