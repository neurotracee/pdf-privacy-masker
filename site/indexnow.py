"""
IndexNow 提交脚本：内容更新后跑一次，让 Bing / Yandex / Seznam 立刻来抓。

用法：
    python indexnow.py            # 提交首页、英文首页、各内容页与隐私政策页（共 15 条）
    python indexnow.py 全部        # 同上（占位参数，方便记）

说明：
- 校验方式是「站点根目录放一个 <key>.txt，内容就是 key 本身」。key 文件已经提交进仓库，
  文件名即 key，脚本自动从仓库根目录找。
- 不支持国内三家：百度、搜狗、360 都不支持 IndexNow，它们各自要登录后台提交。
- 返回 200 或 202 都算「已接受」，不等于「已收录」。收录状态用 site: 查询自己看。
"""

import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).parent
HOST = 'neurotracee.github.io'
BASE = f'https://{HOST}/pdf-privacy-masker/'
PAGES = [BASE, BASE + 'en/', BASE + 'limits.html', BASE + 'faq.html',
         BASE + 'en/limits.html', BASE + 'en/faq.html',
         BASE + 'redact-text-layer.html', BASE + 'offline.html', BASE + 'id-card.html',
         BASE + 'auto-redact.html',
         BASE + 'en/redact-text-layer.html', BASE + 'en/offline.html',
         BASE + 'en/id-card.html',
         BASE + 'privacy.html', BASE + 'en/privacy.html']

ENDPOINTS = ['https://api.indexnow.org/indexnow', 'https://www.bing.com/indexnow']


def find_key():
    for f in ROOT.glob('*.txt'):
        if len(f.stem) == 32 and all(c in '0123456789abcdef' for c in f.stem):
            return f.stem
    return None


def main():
    key = find_key()
    if not key:
        print('没找到 32 位十六进制的 key 文件，先按 IndexNow 规则在站点根目录放一个')
        return 1
    payload = {
        'host': HOST,
        'key': key,
        'keyLocation': f'{BASE}{key}.txt',
        'urlList': PAGES,
    }
    data = json.dumps(payload).encode('utf-8')
    for ep in ENDPOINTS:
        req = urllib.request.Request(
            ep, data=data, method='POST',
            headers={'Content-Type': 'application/json; charset=utf-8'})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                print(f'{ep} -> HTTP {r.status}')
        except urllib.error.HTTPError as e:
            print(f'{ep} -> HTTP {e.code}')
        except Exception as e:
            print(f'{ep} -> 失败：{e}')
    print(f'已提交 {len(PAGES)} 条 URL，key={key}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
