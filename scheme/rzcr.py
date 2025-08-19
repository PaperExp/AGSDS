import random
from scheme.base_scheme import BaseServer, BaseClient

class rzcr_server(BaseServer):
    def __init__(self) -> None:
        # global arguments
        self.chunk_len = 128
        self.index_idc = {}
        self.d1 = 1
        self.d2 = 2
    
    def __search_chunks(self, idxs):
        exist_mark = []
        for idx in idxs:
            if idx in self.index_idc.keys():
                exist_mark.append(1)
            else:
                exist_mark.append(0)
        return exist_mark
    
    def __get_exist_chunks_num(self, exist_mark):
        return sum(exist_mark)
    
    def upload(self, idxs):
        exist_mark = self.__search_chunks(idxs)
        for idx in idxs:
            self.index_idc[idx] = 1
        
        k = len(exist_mark) - self.__get_exist_chunks_num(exist_mark)
        return k + random.randint(self.d1, self.d2)
    
class rzcr_client(BaseClient):
    def __init__(self, server:rzcr_server) -> None:
        # global arguments
        self.server = server

    def upload(self, idxs):
        return self.server.upload(idxs)