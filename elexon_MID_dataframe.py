from elexon_dataframe import ElexonDataFrame

class ElexonMIDDataFrame(ElexonDataFrame):
    def __init__(self, df):
        super().__init__(df)
    
    def clean(self):
        pass
