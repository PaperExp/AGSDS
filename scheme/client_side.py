from scheme.base_scheme import BaseServer, BaseClient

class client_side_server(BaseServer):
    def __init__(self) -> None:
        # global arguments
        self.chunk_len = 128
        self.index_idc = {}
    
    def upload(self, idxs):
        rst = 0
        for idx in idxs:
            if idx in self.index_idc.keys():
                pass
            else:
                rst += 1
                self.index_idc[idx] = 1
        return rst
        
class client_side_client(BaseClient):
    def __init__(self, server:client_side_server) -> None:
        # global arguments
        self.server = server

    def upload(self, idxs):
        return self.server.upload(idxs)