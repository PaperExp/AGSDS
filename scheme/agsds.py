import random
import math
from scheme.base_scheme import BaseServer, BaseClient
from scheme.BloomFilter import BloomFilter

class agsds_server(BaseServer):
    def __init__(self) -> None:
        # global arguments
        self.chunk_len = 128
        self.index_idc = {}
        self.Nt = 3
        self.bf = BloomFilter(64, 6)
    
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
    
    def __rrds_response(self, m, N) -> int:
        '''
        Response function for RRDS
        Args:
            m: the number of chunks that do not exist in the server
            N: the total number of chunks
        Returns:
            int: the number of chunks that the client should upload
        '''
        if m == 0:
            return 1
        if m == 1 and N == 2:
            return 1
        if m == N or m == N - 1:
            return N
        if m > N:
            ValueError("The number of chunks is greater than N.")
        return m

    # n0 >= 2 * n1
    def __case1(self, exist_mark):
        n1 = self.__get_exist_chunks_num(exist_mark)
        # 列表第0元素为非重复块的个数，第1元素为总块的个数
        g = [[0, 0]]
        for i in range(n1):
            g.append([1, 2])
        cnt0 = 0
        for i in range(len(exist_mark)):
            if exist_mark[i] == 0:
                cnt0 += 1
                if cnt0 > n1:
                    D = self.bf.compute(i.to_bytes(8, 'big')) % (n1 + 1)
                    g[D][0] += 1
                    g[D][1] += 1
        response = 0
        if g[0][1] != 0:
            response += self.__rrds_response(g[0][0], g[0][1])
        for group in g[1:]:
            response += self.__rrds_response(group[0], group[1])
        return response
    
    # n1 < n0 < 2 * n1
    def __case2(self, exist_mark):
        n1 = self.__get_exist_chunks_num(exist_mark)
        n0 = len(exist_mark) - n1
        l1 = random.randint(1, n1 - 1)
        l0 = random.randint(1, n1 - 1)
        return self.__rrds_response(l0, l0 + l1) + self.__rrds_response(n1 - l0, n1 - l0 + n1 - l1) + n0 - n1

    # n1 >= 2 * n0
    def __case3(self, exist_mark):
        n1 = self.__get_exist_chunks_num(exist_mark)
        n0 = len(exist_mark) - n1
        return n0 + random.randint(0, n1 - n0)

    # n0 < n1 < 2 * n0
    def __case4(self, exist_mark):
        n1 = self.__get_exist_chunks_num(exist_mark)
        n0 = len(exist_mark) - n1
        l1 = random.randint(1, n0 - 1)
        l0 = random.randint(1, n0 - 1)
        return self.__rrds_response(l0, l0 + l1) + self.__rrds_response(n0 - l0, n0 - l0 + n0 - l1) + random.randint(0, n1 - n0)

    # n0 == n1
    def __case5(self, exist_mark):
        n1 = self.__get_exist_chunks_num(exist_mark)
        n0 = len(exist_mark) - n1
        l1 = random.randint(1, n1 // 2)
        l0 = random.randint(max(2 * l1, math.ceil((l1 + n0) / 2)), n0)
        gd1 = []
        for i in range(l0):
            gd1.append(0)
        for i in range(l1):
            gd1.append(1) 
        gd2 = []
        for i in range(n0 - l0):
            gd2.append(0)
        for i in range(n1 - l1):
            gd2.append(1)
        return self.__case1(gd1) + self.__case3(gd2)

    def upload(self, idxs):
        exist_mark = self.__search_chunks(idxs)
        for idx in idxs:
            self.index_idc[idx] = 1
        
        N = len(idxs)
        if N <= self.Nt:
            return N
        
        n1 = self.__get_exist_chunks_num(exist_mark)
        n0 = N - n1
        if n1 == N:
            return random.randint(1, N - 1)
        if n0 == N:
            return N

        # n0 >= 2 * n1
        if n0 >= 2 * n1:
            return self.__case1(exist_mark)
        # n1 < n0 < 2 * n1
        elif n0 > n1 and n0 < 2 * n1:
            return self.__case2(exist_mark)
        # n0 == n1
        elif n0 == n1:
            return self.__case5(exist_mark)
        # n0 < n1 < 2 * n0
        elif n0 < n1 and n1 < 2 * n0:
            return self.__case4(exist_mark)
        # n1 >= 2 * n0
        else:
            return self.__case3(exist_mark)
    
class agsds_client(BaseClient):
    def __init__(self, server:agsds_server) -> None:
        # global arguments
        self.server = server

    def upload(self, idxs):
        return self.server.upload(idxs)
