import hashlib
import os
import sys

from lib.fgen import readDir
from lib.fgen import generate_random_bytes

from scheme.base_scheme import BaseServer
from scheme.mbos import mbos_server
from scheme.agsds import agsds_server

rst_path = './result/secu/'
db_path = ('../db/maildir/', '../db/linux-log/var/log/')
version_num = 1000
chunk_size = 1 << 7  # 128 B
loop = 1000

def __dvdBlocks(f : bytes, chunk_len : int):
    chunks = []
    for i in range(0, len(f), chunk_len):
        chunks.append(f[i : min(len(f), i + chunk_len)])
    return chunks

def __compute_idx(chunk : bytes):
    hash_func = hashlib.md5(chunk)
    return hash_func.hexdigest()

def __compute_idxs(chunks : list):
    idxs = []
    for chunk in chunks:
        idxs.append(__compute_idx(chunk))
    return idxs

def __init_serv(serv : BaseServer, idxs):
    for idx in idxs:
        serv.index_idc[idx] = 1

def test():
    fps = readDir(db_path[0], 100, 13 << 10)
    public_chunk_rates = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]   # 公共块比例
    test_chunk_cnt = 100    # 用于攻击的总块数

    # 预备输出文件
    with open(rst_path + 'result.csv', 'w') as f:
        f.write('public_chunk_rate, MBOS, AGSDS\n')
    for public_chunk_rate in public_chunk_rates:
        expose_num = [0, 0] # 暴露次数
        # 计算公开块数量和随机块数量，目标快数量为1
        public_chunk_num = int(test_chunk_cnt * public_chunk_rate)
        random_chunk_num = test_chunk_cnt - public_chunk_num - 1
        for i in range(loop):
            schemes = [mbos_server(), agsds_server()]   # 测试的方案
            for fp in fps[0]:
                with open(fp, 'rb') as f:
                    content = f.read()
                chunks = __dvdBlocks(content, chunk_size)
                chunks = chunks[:test_chunk_cnt] # 只测试前test_chunk_cnt个块
                # print(len(chunks))
                idxs = __compute_idxs(chunks)
                for i, serv in enumerate(schemes):
                    __init_serv(serv, idxs)
                    # 可以不遍历，因为只有最后一个块命中的情况下才有暴露风险
                    # 替换 random chunk
                    for j in range(random_chunk_num):
                        idxs[j] = __compute_idx(generate_random_bytes(chunk_size))
                    # 剩余为 public chunks
                    serv_rst = serv.upload(idxs)
                    # 检查是否触发下边界
                    if i == 0:
                        # MBOS 以p的概率至少标记1个块，那么可以认为以p的概率下边界值会+1
                        # 由于p=0.99，概率很高，因此触发下边界值+1的情况也以p的概率是命中的
                        if serv_rst == random_chunk_num or serv_rst == random_chunk_num + 1:
                            expose_num[i] += 1
                    # AGSDS
                    elif i == 1:
                        if serv_rst == random_chunk_num:
                            expose_num[i] += 1
        with open(rst_path + 'result.csv', 'a') as f:
            f.write(str(public_chunk_rate) + ', ')
            for expose in expose_num:
                f.write(str(expose / (loop * fps[1]) * 100) + '%, ')
            f.write('\n')

if __name__ == '__main__':
    if not os.path.exists(rst_path):
        os.makedirs(rst_path)
    test()