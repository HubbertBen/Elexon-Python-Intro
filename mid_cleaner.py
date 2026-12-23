import pandas as pd

from cleaner import Cleaner

class MIDCleaner(Cleaner):
    def clean(self, df):
        fixed_datetimes_df = self.fix_datetimes(df)
        apx_df = self.take_only_apx_data(fixed_datetimes_df)
        self.check_no_more_than_one_row_per_start_time(apx_df)
        reindexed_df = self.sort_and_reindex(apx_df)
        return reindexed_df

    def fix_datetimes(self, df):
        copied_df = df.copy()
        copied_df['startTime'] = pd.to_datetime(copied_df['startTime'])
        copied_df['settlementDate'] = pd.to_datetime(copied_df['settlementDate']).dt.date
        return copied_df

    def take_only_apx_data(self, df):
        return df[df['dataProvider'] == "APXMIDP"].drop('dataProvider', axis=1)

    def check_no_more_than_one_row_per_start_time(self, df):
        duplicated_start_times = df['startTime'].loc[df['startTime'].duplicated()].unique().tolist()
        if len(duplicated_start_times) > 0:
            raise ValueError(f"For the start times {duplicated_start_times}, we saw more than one row when we were only expecting 1.")

    def sort_and_reindex(self, df):
        return df.sort_values('startTime').set_index('startTime')