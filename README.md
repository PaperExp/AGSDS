# 方案AGSDS实验
## 1. 说明
此实验为投稿于*2025 IEEE International Conference on Cloud Computing*的方案AGSDS设计

## 2. 文件结构
- lib/      `基础方法库`
  - exception.py    `异常`
  - fgen.py         `文件、块操作`
- result/   `实验结果`
  - db/     `数据集文件路径缓存`
  - perf/   `性能实验结果`
  - secu/   `安全性实验结果`
- scheme/   `方案实现`
  - agsds.py        `本方案`
  - base_scheme.py  `基类型`
  - BitSet.py       `存储比特位的类`
  - BloomFilter.py  `布隆过滤器`
  - cider.py        `方案[3]`
  - client_side.py  `最基础的用户端去重方案`
  - mbos.py         `方案[4]`
  - rzcr.py         `方案[5]`
  - zeus_enhanced.py    `方案[2]`
  - zeus.py         `方案[1]`
- comm_test.py      `通信开销实验`
- find_files.py     `生成数据集文件路径缓存`
- README.md         `文档`
- secu_test.py      `安全性实验`

## 3. 依赖pip库
- Python3 `version 3.6 or later`
- mmh3 `version 3.1.0`

## 4. 依赖数据集
- Enron Email<sup>[6]</sup>   `下载至../db/maildir/`
- Linux Logs<sup>[7]</sup>    `下载至../db/linux-log/`

## 5. 使用方法
### 5.1 切分Linux Logs数据集
```bash
python3 find_files.py d # 切分Linux Logs至../db/linux-log/var/chunk_log/
```

### 5.2 生成数据集文件路径缓存
```bash
python3 find_files.py f enron   # 生成Enron Email
python3 find_files.py f linux   # 生成Linux Logs
```

### 5.3 性能和安全性实验
``` bash
python3 comm_test.py enron  # Enron Email数据集下的性能实验
python3 comm_test.py linux  # Linux Logs数据集下的性能实验
python3 secu_test.py        # 安全性实验
```

### 5.4 自定义
#### 5.4.1 块长
1. 修改`find_files.py`中的`chunk_sizes`列表
2. 根据5.2重新生成缓存
3. 修改`comm_test.py`中`comm_test_chunksize`方法的`chunk_sizes`列表
4. 修改`comm_test.py`中`comm_test_duplicateRate`方法的`chunk_size`参数
5. 修改`secu_test.py`中的`chunk_size`参数

#### 5.4.2 重复率
1. 修改`comm_test.py`中`comm_test_duplicateRate`方法的`duplicateRates`列表

#### 5.4.3 新增方案
1. 在目录`scheme/`下新增方案，实现抽象类`BaseServer`和`BaseClient`，其中：`BaseServer`的`upload`方法返回方案的响应；`BaseClient`的`upload`方法调用`BaseServer`的`upload`方法，而后从响应中计算出要上传的块数量并返回
2. 在`comm_test.py`和`secu_test.py`中的`servers`、`clients`列表添加对应的方案类
3. 在`comm_test.py`和`secu_test.py`中开销的计算、实验结果的记录部分添加对应的方案类
4. 重复5.3

# 6. 参考文献及链接
[1] C. -M. Yu, S. P. Gochhayat, M. Conti and C. -S. Lu, "Privacy Aware Data Deduplication for Side Channel in Cloud Storage," in IEEE Transactions on Cloud Computing, vol. 8, no. 2, pp. 597-609, 1 April-June 2020, doi: 10.1109/TCC.2018.2794542.  
[2] X. Tang, Y. Zhu and M. Fu, "Comments on “Privacy Aware Data Deduplication for Side Channel in Cloud Storage”," in IEEE Transactions on Cloud Computing, vol. 12, no. 2, pp. 814-817, April-June 2024, doi: 10.1109/TCC.2024.3376996.  
[3] R. Vestergaard, Q. Zhang and D. E. Lucani, "CIDER: A Low Overhead Approach to Privacy Aware Client-side Deduplication," GLOBECOM 2020 - 2020 IEEE Global Communications Conference, Taipei, Taiwan, 2020, pp. 1-6, doi: 10.1109/GLOBECOM42002.2020.  
[4] X. Tang, X. Chen, R. Zhou, L. Sui and T. Zhou, "Marking based Obfuscation Strategy to resist Side Channel Attack in Cross-User Deduplication for Cloud Storage," 2022 IEEE International Conference on Trust, Security and Privacy in Computing and Communications (TrustCom), Wuhan, China, 2022, pp. 547-555, doi: 10.1109/TrustCom56396.2022.00081.  
[5] Y. Chen, C. Jia, G. Ha, X. Shan and H. Chen, "A Secure and Lightweight Client-Side Deduplication Approach for Resisting Side Channel Attacks," ICC 2024 - IEEE International Conference on Communications, Denver, CO, USA, 2024, pp. 1400-1406, doi: 10.1109/ICC51166.2024.10622721.  
[6] <a>https://www.cs.cmu.edu/./enron/</a>  
[7] <a>https://www.kaggle.com/datasets/ggsri123/linux-logs</a>