import hashlib
import os
import sys

from lib.fgen import readDir

rst_path = './result/db/'
db_path = ('../db/maildir/', '../db/linux-log/var/chunk_log/')
normal_rate = 0.8
chunk_sizes = [1 << 7, 1 << 8, 1 << 9, 1 << 10]  # 128, 256, 512, 1024 B

class fake_serv:
    def __init__(self) -> None:
        self.index_idc = {}

    def init(self, idxs):
        for idx in idxs:
            self.index_idc[idx] = 1

    def get_p(self, idxs):
        exist_num = 0
        for idx in idxs:
            if idx in self.index_idc.keys():
                exist_num += 1
        # p = len(unexist) / len(exist)
        if exist_num == 0:
            return 4
        else:
            return (len(idxs) - exist_num) / exist_num

def output_fps(out_f : str, fps : list):
    f = open(rst_path + out_f, 'w')
    for fp in fps:
        f.write(fp + '\n')
    f.close()

def find_files(ds : str):
    fps = []
    init_num = 2000
    if ds == 'enron':
        fps, fcnt = readDir(db_path[0], init_num << 2, 10 << 10) # min file size: 10 KB
        if fcnt < init_num << 2:
            print('Warning: the number of files in enron [%d] is less than %d' % (fcnt, init_num << 2))
    if ds == 'linux':
        fps, fcnt = readDir(db_path[1], init_num << 2, 1024)
        if fcnt < init_num << 2:
            print('Warning: the number of files in linux-log [%d] is less than %d' % (fcnt, init_num << 2))
    for chunk_size in chunk_sizes:
        # output
        output_fps(ds + '_' + str(chunk_size) + '.txt', fps)

def dvd_file(fp : str, out_dir : str):
    lines_num = 60
    f = open(fp, 'r')
    try:
        line = f.readline()
        lnum = 0
        fout = open(out_dir + os.path.basename(fp) + '.0.log', 'w')
        while line:
            fout.write(line)
            line = f.readline()
            lnum += 1
            if lnum % lines_num == 0:
                fout.close()
                fname = out_dir + os.path.basename(fp) + '.' + str(lnum // lines_num) + '.log'
                fout = open(fname, 'w')
        fout.close()
    except UnicodeDecodeError:
        print(fp + ' is not a text file.')
    finally:
        f.close()

def dvd_files(source_path : str, out_dir : str):
    if not os.path.exists(out_dir):
        os.makedirs(out_dir)
    else:
        os.system('rm -f ' + out_dir + '*')
    fps, fcnt = readDir(source_path, 200, 1024)
    for fp in fps:
        dvd_file(fp, out_dir)

if __name__ == '__main__':
    if not os.path.exists(rst_path):
        os.makedirs(rst_path)
    
    if len(sys.argv) != 2 and len(sys.argv) != 3:
        print('Usage: python3 find_files.py f/d [enron/linux]')
        print('f: find files with dataset argument.\nd: divide files without dataset argument.')
        exit(0)
    
    if sys.argv[1] == 'f':
        if len(sys.argv) == 3:
            find_files(sys.argv[2])
        else:
            print('Usage: python3 find_files.py f [enron/linux]')
            exit(0)
    elif sys.argv[1] == 'd':
        if len(sys.argv) == 2:
            dvd_files('../db/linux-log/var/log/', db_path[1])
        else:
            print('Usage: python3 find_files.py d')
            exit(0)