"""更新检查的「翻页」回归：版本发满 20 个以后，还能查到最新版。

补的是一个 2026-11 实际踩到的坑：Gitee 的 releases 列表按**旧 → 新**排，
接口地址写死 ``per_page=20``，于是第 21 个版本以后的内容永远看不到。
仓库当时有 26 个 Release，程序却坚定地认为最新版是 1.4.8.0——
已经装了 1.4.9.x 的用户再点「检查更新」只会得到「已是最新」，
这个 bug 不报错、不弹窗，用户只会觉得「作者不更新了」。

现在的规则：
- 第一页取满 20 条才继续翻页，最多翻 5 页（100 个版本）；
- 翻页失败（网络错误 / 限流）不能把整个通道判成「连不上」，用已有数据继续；
- 第一页本身失败，仍然按老规矩交给下一个通道。

跑法：python dev/test_update_paging.py
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pdfmask_update as U  # noqa: E402

PAGE = "https://gitee.com/bio234/pdf-privacy-masker/releases"
SUFFIX = ".exe"


def rel(tag):
    name = "PDFPrivacyMasker-%s.exe" % tag.lstrip("v")
    return {
        "tag_name": tag,
        "html_url": "%s/tag/%s" % (PAGE, tag),
        "body": "",
        "draft": False,
        "assets": [{"name": name,
                    "browser_download_url": "%s/download/%s/%s" % (PAGE, tag, name)}],
    }


def chan():
    return {"name": "gitee", "label": "Gitee", "api": U.GITEE_API, "page": PAGE}


class PagingTest(unittest.TestCase):
    def setUp(self):
        self.saved_first = U._fetch_with_retry
        self.saved_fetch = U._fetch
        self.page_calls = []

    def tearDown(self):
        U._fetch_with_retry = self.saved_first
        U._fetch = self.saved_fetch

    def stub(self, first, pages):
        """first: 第一页返回；pages: {页码: 返回值或异常实例}。"""
        U._fetch_with_retry = lambda ch, ua, tries: first

        def fake(api, ua, bypass_proxy=False, timeout=None):
            page = int(api.rsplit("page=", 1)[-1]) if "page=" in api else 1
            self.page_calls.append(page)
            got = pages.get(page)
            if isinstance(got, Exception):
                raise got
            return got

        U._fetch = fake

    def test_oldest_first_needs_second_page(self):
        """Gitee 是旧→新：20 个旧版本占满第一页，最新版在第 2 页。"""
        old = [rel("v1.3.%d" % i) for i in range(20)]
        self.stub(old, {2: [rel("v1.4.10.1")]})
        data = U._fetch_releases(chan(), "ua", 1)
        self.assertEqual(len(data), 21)
        self.assertEqual(U.parse_releases(data, SUFFIX, PAGE)["ver"], (1, 4, 10, 1))
        self.assertEqual(self.page_calls, [2])

    def test_stops_when_page_not_full(self):
        """第一页没取满就说明没有下一页，别多发一次请求。"""
        self.stub([rel("v1.4.1")], {})
        data = U._fetch_releases(chan(), "ua", 1)
        self.assertEqual(len(data), 1)
        self.assertEqual(self.page_calls, [])

    def test_second_page_error_keeps_first(self):
        """第 2 页炸了不能把通道判死：第一页的数据照用。"""
        old = [rel("v1.3.%d" % i) for i in range(20)]
        self.stub(old, {2: RuntimeError("boom")})
        data = U._fetch_releases(chan(), "ua", 1)
        self.assertEqual(len(data), 20)
        self.assertEqual(U.parse_releases(data, SUFFIX, PAGE)["ver"], (1, 3, 19, 0))

    def test_second_page_rate_limited_keeps_first(self):
        """第 2 页被限流：立刻收手，但保留已经拿到的结果。"""
        old = [rel("v1.3.%d" % i) for i in range(20)]
        self.stub(old, {2: U.RateLimited("Gitee", 403)})
        data = U._fetch_releases(chan(), "ua", 1)
        self.assertEqual(len(data), 20)

    def test_first_page_error_still_raises(self):
        """第一页失败仍然是通道失败，必须让上层换通道，不能吞掉。"""
        def boom(ch, ua, tries):
            raise RuntimeError("offline")

        U._fetch_with_retry = boom
        with self.assertRaises(RuntimeError):
            U._fetch_releases(chan(), "ua", 1)

    def test_page_url_keeps_per_page(self):
        self.assertTrue(U._page_url(U.GITEE_API, 1) == U.GITEE_API)
        self.assertIn("per_page=20", U._page_url(U.GITEE_API, 3))
        self.assertIn("&page=3", U._page_url(U.GITEE_API, 3))


if __name__ == "__main__":
    unittest.main(verbosity=2)
