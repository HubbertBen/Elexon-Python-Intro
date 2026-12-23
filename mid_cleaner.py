import pandas as pd

from cleaner import Cleaner

class MIDCleaner(Cleaner):
    def clean(self, df):
        fixed_datetimes_df = self.fix_datetimes(df)
        apx_df = self.take_only_apx_data(fixed_datetimes_df)
        self.check_only_one_row_per_start_time(apx_df)
        reindexed_df = self.sort_and_reindex(apx_df)
        return reindexed_df

    def fix_datetimes(self, df):
        copied_df = df.copy()
        copied_df['startTime'] = pd.to_datetime(copied_df['startTime'])
        copied_df['settlementDate'] = pd.to_datetime(copied_df['settlementDate']).dt.date
        return copied_df

    def take_only_apx_data(self, df):
        return df[df['dataProvider'] == "APXMIDP"]

    def check_only_one_row_per_start_time(  self, df):
        for startTime, startTime_df in df.groupby('startTime'):
            num_rows = len(startTime_df)
            if num_rows != 1:
                raise ValueError(f"For the startTime {startTime}, we saw {num_rows} rows but were expecting 1.")

    def sort_and_reindex(self, df):
        return df.sort_values('startTime').reset_index(drop=True).set_index('startTime')