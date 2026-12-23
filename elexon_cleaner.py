from abc import ABC, abstractmethod

class ElexonCleaner(ABC):
    @abstractmethod
    def clean(self, df):
        pass
