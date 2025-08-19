from abc import ABC, abstractmethod

class BaseServer(ABC):
    @abstractmethod
    def upload(self, idxs):
        pass

class BaseClient(ABC):
    @abstractmethod
    def upload(self, idxs):
        pass