import ssl
import threading
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

# 忽略SSL证书验证
ssl._create_default_https_context = ssl._create_unverified_context

urls = ["http://httpbin.org/get"] * 10
UTF_8 = 'utf-8'


def fetch(url) -> str:
    with urllib.request.urlopen(url) as response:
        print(f'request url:{url} finished, thread:{threading.current_thread().name}')
        return response.read()


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=8, thread_name_prefix='pool') as pool:
        futures = [pool.submit(fetch, url) for url in urls]
        for future in as_completed(futures):
            try:
                data = future.result()
                print(f"future:{future}, data:{len(data)}")
            except Exception as exception:
                print("failed:", exception)
