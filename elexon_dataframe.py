from abc import ABC, abstractmethod

class ElexonDataFrame(ABC):
    def __init__(self, df):
        self.df = df

    @abstractmethod
    def clean(self):
        pass
