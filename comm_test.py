import hashlib
import os
import sys

from lib.fgen import readDir

from scheme.zeus import zeus_server, zeus_client
from scheme.zeus_enhanced import zeus_enhanced_server, zeus_enhanced_client
from scheme.cider import cider_server, cider_client
from scheme.mbos import mbos_server, mbos_client
from scheme.rzcr import rzcr_server, rzcr_client
from scheme.agsds import agsds_server, agsds_client
from scheme.client_side import client_side_server, client_side_client

rst_path = './result/perf/'
loop = 20

def __dvdBlocks(f : bytes, chunk_len : int):
    idxs = []
    for i in range(0, len(f), chunk_len):
        hash_func = hashlib.md5(f[i : min(len(f), i + chunk_len)])
        idxs.append(hash_func.hexdigest())
    return idxs

def __init_serv(serv, idxs):
    for idx in idxs:
        serv.index_idc[idx] = 1

def read_db_files(db : str, chunk_size : int):
    path_file = './result/db/' + db + '_' + str(chunk_size) + '.txt'
    fps = []
    f = open(path_file, 'r')
    for line in f.readlines():
        fps.append(line.strip())
    return fps

def out_file(fname : str, rst : list):
    with open(rst_path + fname, 'w') as f:
        for row in rst:
            for col in row:
                f.write(str(col) + ', ')
            f.write('\n')

def comm_test_chunksize(ds : str):
    chunk_sizes = [1 << 7, 1 << 8, 1 << 9, 1 << 10]  # 128, 256, 512, 1024 B
    # ZEUS Enhanced-ZEUS CIDER MBOS RZCR AGSDS Simple-Client-Side
    # chunk size: 128, 256, 512, 1024 B
    exp_rsts = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    for chunk_size in chunk_sizes:
        fps = read_db_files(ds, chunk_size)
        for i in range(loop):
            servers = [zeus_server(), zeus_enhanced_server(), cider_server(), mbos_server(), rzcr_server(), agsds_server(), client_side_server()]
            clients = [zeus_client(servers[0]), zeus_enhanced_client(servers[1]), cider_client(servers[2]), mbos_client(servers[3]), rzcr_client(servers[4]), agsds_client(servers[5]), client_side_client(servers[6])]
            # upload files
            for fp in fps:
                with open(fp, 'rb') as f:
                    idxs = __dvdBlocks(f.read(), chunk_size)
                # init server
                init_num = int(len(idxs) * 0.4)
                for serv in servers:
                    __init_serv(serv, idxs[:init_num])
                zeus_comm = clients[0].upload(idxs)
                zeus_enhanced_comm = clients[1].upload(idxs)
                cider_comm = clients[2].upload(idxs)
                mbos_comm = clients[3].upload(idxs)
                rzcr_comm = clients[4].upload(idxs)
                agsds_comm = clients[5].upload(idxs)
                client_side_comm = clients[6].upload(idxs)
                exp_rsts[0][chunk_sizes.index(chunk_size)] += zeus_comm * chunk_size
                exp_rsts[1][chunk_sizes.index(chunk_size)] += zeus_enhanced_comm * chunk_size
                exp_rsts[2][chunk_sizes.index(chunk_size)] += cider_comm * chunk_size
                exp_rsts[3][chunk_sizes.index(chunk_size)] += mbos_comm * chunk_size
                exp_rsts[4][chunk_sizes.index(chunk_size)] += rzcr_comm * chunk_size
                exp_rsts[5][chunk_sizes.index(chunk_size)] += agsds_comm * chunk_size
                exp_rsts[6][chunk_sizes.index(chunk_size)] += client_side_comm * chunk_size
        for i in range(7):
            exp_rsts[i][chunk_sizes.index(chunk_size)] /= loop
    out_file('comm_test_chunksize_' + ds + '.csv', exp_rsts)

def comm_test_duplicateRate(ds : str):
    chunk_size = 256
    # duplicateRates = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
    duplicateRates = [0.26, 0.27, 0.28, 0.29, 0.30, 0.31, 0.32, 0.33, 0.34]
    # ZEUS Enhanced-ZEUS CIDER MBOS RZCR AGSDS
    exp_rsts = []
    for i in range(7):
        exp_rsts.append([0, 0, 0, 0, 0, 0, 0, 0, 0])
    fps = read_db_files(ds, chunk_size)
    for duplicateRate in duplicateRates:
        for i in range(loop):
            servers = [zeus_server(), zeus_enhanced_server(), cider_server(), mbos_server(), rzcr_server(), agsds_server(), client_side_server()]
            clients = [zeus_client(servers[0]), zeus_enhanced_client(servers[1]), cider_client(servers[2]), mbos_client(servers[3]), rzcr_client(servers[4]), agsds_client(servers[5]), client_side_client(servers[6])]
            # upload files
            for fp in fps:
                with open(fp, 'rb') as f:
                    idxs = __dvdBlocks(f.read(), chunk_size)
                # init server
                init_num = int(len(idxs) * duplicateRate)
                for serv in servers:
                    __init_serv(serv, idxs[:init_num])
                zeus_comm = clients[0].upload(idxs)
                zeus_enhanced_comm = clients[1].upload(idxs)
                cider_comm = clients[2].upload(idxs)
                mbos_comm = clients[3].upload(idxs)
                rzcr_comm = clients[4].upload(idxs)
                agsds_comm = clients[5].upload(idxs)
                client_side_comm = clients[6].upload(idxs)
                exp_rsts[0][duplicateRates.index(duplicateRate)] += zeus_comm * chunk_size
                exp_rsts[1][duplicateRates.index(duplicateRate)] += zeus_enhanced_comm * chunk_size
                exp_rsts[2][duplicateRates.index(duplicateRate)] += cider_comm * chunk_size
                exp_rsts[3][duplicateRates.index(duplicateRate)] += mbos_comm * chunk_size
                exp_rsts[4][duplicateRates.index(duplicateRate)] += rzcr_comm * chunk_size
                exp_rsts[5][duplicateRates.index(duplicateRate)] += agsds_comm * chunk_size
                exp_rsts[6][duplicateRates.index(duplicateRate)] += client_side_comm * chunk_size
        for i in range(7):
            exp_rsts[i][duplicateRates.index(duplicateRate)] /= loop
    out_file('comm_test_duplicateRate_' + ds + '.csv', exp_rsts)

def test(ds : str):
    print('Start communication test...')
    print('Dataset: %s' % ds)
    # print('Test different chunk size...')
    # comm_test_chunksize(ds)
    print('Test different duplicate rate...')
    comm_test_duplicateRate(ds)
    print('Communication test done.')

if __name__ == '__main__':
    if not os.path.exists(rst_path):
        os.makedirs(rst_path)
    if len(sys.argv) < 2:
        print('Usage: python3 comm_test.py <dataset>')
        print('dataset: enron, linux')
        exit(0)
    test(sys.argv[1])