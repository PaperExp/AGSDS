import hashlib
from scheme.base_scheme import BaseServer, BaseClient

class zeus_enhanced_server(BaseServer):
    def __init__(self) -> None:
        # global arguments
        self.chunk_len = 128
        self.index_idc = {}
        self.__init_response_table()

    def __init_response_table(self):
        self.resp_table = {}
        self.resp_table[0b000] = 3
        self.resp_table[0b001] = 3
        self.resp_table[0b010] = 3
        self.resp_table[0b100] = 3
        self.resp_table[0b011] = 1
        self.resp_table[0b101] = 1
        self.resp_table[0b110] = 1
        self.resp_table[0b111] = 1
    
    def __get_reponse(self, c1:int, c2:int, c3:int) -> int:
        c123 = ((c1 & 0b01) << 2) | ((c2 & 0b1) << 1) | (c3 & 0b1)
        return self.resp_table[c123]

    def __search_chunks(self, idxs):
        exist_mark = []
        for idx in idxs:
            if idx in self.index_idc.keys():
                exist_mark.append(1)
            else:
                exist_mark.append(0)
        return exist_mark
    
    def upload(self, idxs):
        exist_mark = self.__search_chunks(idxs)
        for idx in idxs:
            self.index_idc[idx] = 1
        
        rst = []
        for i in range(0, len(exist_mark) - 2, 3):
            rst.append(self.__get_reponse(exist_mark[i], exist_mark[i + 1], exist_mark[i + 2]))

        if len(exist_mark) % 3 == 1:
            # the final 2 chunks are public chunks, existence are both 1
            rst.append(1)
        if len(exist_mark) % 3 == 2:
            # the final 1 chunk is a public chunk, existence is 1
            rst.append(self.__get_reponse(exist_mark[-2], exist_mark[-1], 1))
        return rst
    
class zeus_enhanced_client(BaseClient):
    def __init__(self, server:zeus_enhanced_server) -> None:
        # global arguments
        self.server = server

    def upload(self, idxs):
        rst = self.server.upload(idxs)
        chunks_num = 0
        for chunk in rst:
            chunks_num += chunk
        return chunks_num