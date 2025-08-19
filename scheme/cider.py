import hashlib
import random
from scheme.base_scheme import BaseServer, BaseClient

class cider_server(BaseServer):
    def __init__(self) -> None:
        # global arguments
        self.chunk_len = 128
        self.K = 10000
        self.index_idc = {}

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
        # if (len(idxs) > self.K):
        #     raise ValueError("The number of chunks is greater than K.")
        exist_mark = self.__search_chunks(idxs)
        for idx in idxs:
            self.index_idc[idx] = 1
        
        upload_chunks_num = len(exist_mark) - self.__get_exist_chunks_num(exist_mark)
        if upload_chunks_num == len(idxs):
            return upload_chunks_num
        else:
            return upload_chunks_num + random.randint(0, 1)
        
class cider_client(BaseClient):
    def __init__(self, server:cider_server) -> None:
        # global arguments
        self.server = server

    def upload(self, idxs):
        return self.server.upload(idxs)