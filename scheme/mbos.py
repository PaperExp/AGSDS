import hashlib
import random
from scheme.base_scheme import BaseServer, BaseClient

class mbos_server(BaseServer):
    def __init__(self) -> None:
        # global arguments
        self.chunk_len = 128
        self.K = 10000
        self.p = 0.99
        self.p1 = 0.5
        self.p2 = 0.8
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
    
    # Pre-Processing
    def __pre_process(self, exist_mark):
        N = len(exist_mark)
        u = int((random.random() * (self.p2 - self.p1) + self.p1) * N)
        mark_index = random.sample(range(N), u)
        for idx in mark_index:
            exist_mark[idx] = 0
        return exist_mark
    
    def upload(self, idxs):
        # if (len(idxs) > self.K):
        #     raise ValueError("The number of chunks is greater than K.")
        exist_mark = self.__search_chunks(idxs)
        for idx in idxs:
            self.index_idc[idx] = 1
        
        H = self.__get_exist_chunks_num(exist_mark)
        N = len(idxs)
        threshold = random.random()
        redundancy_num = 0
        if threshold > 1 - self.p and threshold < 0.5:
            redundancy_num = 1
        elif threshold >= 0.5 and threshold < self.p:
            redundancy_num = 2
        elif threshold >= self.p:
            redundancy_num = 3
        if (H / N) <= self.p:
            return N - H + redundancy_num
        else:
            exist_mark = self.__pre_process(exist_mark)
            H = self.__get_exist_chunks_num(exist_mark)
            return N - H + redundancy_num
        
class mbos_client(BaseClient):
    def __init__(self, server:mbos_server) -> None:
        # global arguments
        self.server = server

    def upload(self, idxs):
        return self.server.upload(idxs)