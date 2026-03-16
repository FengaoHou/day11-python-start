import requests
import urllib3
import sys
from concurrent.futures import ThreadPoolExecutor

# 关闭 SSL 警告
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 参数检查
if len(sys.argv) < 4:
    print("Usage: python dir_scanner.py <target_url> <threads> <wordlist_file>")
    sys.exit()

target = sys.argv[1]
threads = int(sys.argv[2])
wordlist_file = sys.argv[3]


# 扫描函数
def scan_path(path):
    path = path.strip()

    # 跳过空行和注释
    if not path or path.startswith("#"):
        return

    url = target + "/" + path

    try:
        response = requests.get(url, verify=False, timeout=5)

        # 显示扫描进度
        print("[SCAN]", url, response.status_code)

        # 如果不是404，说明可能存在
        if response.status_code != 404:
            print("[FOUND]", url, response.status_code)

    except:
        print("[ERROR]", url)


# 读取字典文件
with open(wordlist_file) as f:
    paths = f.readlines()

# 创建线程池
with ThreadPoolExecutor(max_workers=threads) as executor:
    executor.map(scan_path, paths)