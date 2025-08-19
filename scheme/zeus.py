import hashlib
from scheme.base_scheme import BaseServer, BaseClient

class zeus_server(BaseServer):
    def __init__(self) -> None:
        # global arguments
        self.chunk_len = 128
        self.index_idc = {}
    
    def __search_chunks(self, idxs):
        exist_mark = []
        for idx in idxs:
            if idx in self.index_idc.keys():
                exist_mark.append(True)
            else:
                exist_mark.append(False)
        return exist_mark
    
    def upload(self, idxs):
        exist_mark = self.__search_chunks(idxs)
        for idx in idxs:
            self.index_idc[idx] = 1
        
        rst = []
        for i in range(0, len(exist_mark) - 1, 2):
            if (not exist_mark[i]) and (not exist_mark[i + 1]):
                rst.append(2)
            else:
                rst.append(1)
        if len(exist_mark) & 1 != 0:
            rst.append(1)
            exist_mark = exist_mark[:-1]
        return rst
    
class zeus_client(BaseClient):
    def __init__(self, server:zeus_server) -> None:
        # global arguments
        self.server = server

    def upload(self, idxs):
        rst = self.server.upload(idxs)
        chunks_num = 0
        for chunk in rst:
            chunks_num += chunk
        return chunks_num