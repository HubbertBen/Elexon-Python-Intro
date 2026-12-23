from abc import ABC, abstractmethod

class ElexonDataFrame(ABC):
    @abstractmethod
    def clean(self, df):
        pass
