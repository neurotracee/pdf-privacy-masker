# -*- coding: utf-8 -*-
"""更新源默认选择的回归自检（v1.4.12.17 起：多维综合判定）。

历史坑：默认更新源曾把「界面语言」当「用户在哪个国家」；后来又只靠
「系统语言 + 时区」两项，容易因为一项偶然因素（英文系统、时区设错）把
国内用户带去连不上的 GitHub。

现在的规则：默认国内优先（Gitee），先给 +2 底分，再按四个维度加权：
  - 系统语言：中文 +1 / 明确外语 -1；
  - 系统地区：CN/HK/MO/TW +2 / 明确其它地区 -1；
  - 时区：UTC+8 +2，UTC+7/+9 +1，其它已知时区 -2；
  - IP 归属：国内 +4 / 明确海外 -3 / 查询失败记 0。
总分 >= 1 判为国内环境（Gitee 优先），否则海外环境（GitHub 优先）；
任何维度取不到都记 0，全部取不到仍有底分 +2 → 默认 Gitee；单一外语信号（-1）也不足以翻成 GitHub。界面语言不参与。

跑法：python dev/test_source_pick.py
"""

import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pdfmask_update as U  # noqa: E402


class SourcePickTest(unittest.TestCase):
    def pick(self, lang="zh", region="CN", offset=8.0, ip="domestic", ui_lang=None):
        sig = {"lang": lang, "region": region, "utc_offset": offset, "ip": ip}
        with mock.patch.object(U, "source_signals", return_value=sig):
            return U.resolve_source("auto", ui_lang, probe=False)

    def test_domestic_environment_uses_gitee(self):
        self.assertEqual(self.pick("zh", "CN", 8.0, "domestic"), "gitee")
        self.assertEqual(self.pick("zh", "CN", 8.0, None), "gitee", "IP 查不到时其余国内信号仍足够")

    def test_foreign_environment_uses_github(self):
        self.assertEqual(self.pick("other", "US", -5.0, "foreign"), "github")
        self.assertEqual(self.pick("other", "JP", 9.0, "foreign"), "github")

    def test_single_condition_is_not_enough(self):
        # 只有界面/系统语言是英文，其余都是国内 → 仍走 Gitee（不因单一条件翻车）
        self.assertEqual(self.pick("other", "CN", 8.0, None), "gitee")
        # 只有时区在东八区，其余语言/地区指向海外且 IP 未知：底分 +2、语言 -1、地区 -1、时区 +2 = 2 → Gitee
        self.assertEqual(self.pick("other", "US", 8.0, None), "gitee", "东八区 + 底分兜底")
        # 明确海外 IP 能压过东八区（语言外语、地区海外、IP 海外）
        self.assertEqual(self.pick("other", "US", 8.0, "foreign"), "github")

    def test_ip_confirms_domestic_when_other_signals_foreign(self):
        # 外语系统 + 海外时区，但 IP 在国内：+2-1-1-2+4 = 2 → 仍按国内网络 Gitee
        self.assertEqual(self.pick("other", "US", -5.0, "domestic"), "gitee")

    def test_chinese_abroad_uses_github(self):
        # 中文系统但在海外时区、海外 IP：+2+1+2-2-3 = 0 → GitHub
        self.assertEqual(self.pick("zh", "CN", -5.0, "foreign"), "github")

    def test_chinese_domestic_beats_foreign_ip(self):
        # 中文/中国地区/东八区，仅 IP 落在海外（代理等）：+2+1+2+2-3 = 4 → Gitee
        self.assertEqual(self.pick("zh", "CN", 8.0, "foreign"), "gitee")

    def test_unknown_environment_falls_back_to_gitee(self):
        self.assertEqual(self.pick(None, None, None, None), "gitee")
        self.assertEqual(self.pick(None, None, 8.0, None), "gitee")
        self.assertEqual(self.pick("other", None, None, None), "gitee", "外语但地区/时区/IP 都未知时默认兜底")

    def test_ui_language_never_changes_the_source(self):
        for lang in (None, "en", "en-US", "zh", ""):
            self.assertEqual(self.pick("zh", "CN", 8.0, "domestic", lang), "gitee",
                             "界面语言=%r 不该把中文用户赶到 GitHub" % lang)

    def test_region_and_hk_mo_tw_are_domestic(self):
        for r in ("CN", "HK", "MO", "TW", "cn"):
            self.assertEqual(self.pick("zh", r, 8.0, None), "gitee")

    def test_explicit_choice_wins(self):
        with mock.patch.object(U, "source_signals",
                               return_value={"lang": "other", "region": "US",
                                             "utc_offset": -5.0, "ip": "foreign"}):
            self.assertEqual(U.resolve_source("gitee"), "gitee")
            self.assertEqual(U.resolve_source("github"), "github")
            self.assertEqual(U.resolve_source("GITHUB"), "github")
            self.assertEqual(U.resolve_source("cnb"), "cnb")
            self.assertEqual(U.resolve_source(" AtomGit "), "atomgit")
            self.assertEqual(U.source_order("cnb"), ["cnb", "gitee", "atomgit", "github"])
            self.assertEqual(U.source_order("atomgit"), ["atomgit", "gitee", "cnb", "github"])
            self.assertEqual(U.source_order("gitee"), ["gitee", "cnb", "atomgit", "github"])
            self.assertEqual(U.source_order("github"), ["github", "gitee", "cnb", "atomgit"])
            self.assertEqual(U.forced_source("auto"), None)
            self.assertEqual(U.forced_source("nonsense"), None)

    def test_ip_parsers_and_score(self):
        self.assertEqual(U._parse_ipip_text("当前 IP：1.1.1.1  来自于：中国 山西 大同 移动"), "domestic")
        self.assertEqual(U._parse_ipip_text("当前 IP：8.8.8.8  来自于：美国 加利福尼亚"), "foreign")
        self.assertEqual(U._parse_ipip_text("当前 IP：10.0.0.1  来自于：局域网"), None)
        self.assertEqual(U._parse_pconline_text('{"ip":"1.1.1.1","pro":"广东省","city":"深圳市"}'), "domestic")
        self.assertEqual(U._parse_pconline_text('{"ip":"8.8.8.8","pro":"美国","city":""}'), "foreign")
        self.assertEqual(U._parse_pconline_text("not json"), None)
        self.assertEqual(U.score_source_signals("other", "US", -5.0, "foreign"), -5)
        self.assertEqual(U.source_order("gitee"), ["gitee", "cnb", "atomgit", "github"])
        self.assertEqual(U.source_order("github"), ["github", "gitee", "cnb", "atomgit"])
        self.assertEqual(U.mirror_asset_url("cnb", "v1.2.3", "a.exe"),
                         "https://cnb.cool/neurotracee/pdf-privacy-masker/-/releases/download/v1.2.3/a.exe")
        self.assertEqual(U.mirror_asset_url("atomgit", "v1.2.3", "a.exe"),
                         "https://atomgit.com/neurotracee/pdf-privacy-masker/releases/download/v1.2.3/a.exe")
        self.assertTrue(U.allowed_download("https://cnb.cool/neurotracee/pdf-privacy-masker/-/releases/download/v1.2.3/a.exe"))
        self.assertTrue(U.allowed_download("https://atomgit.com/neurotracee/pdf-privacy-masker/releases/download/v1.2.3/a.exe"))
        self.assertTrue(U.allowed_download("https://raw.atomgit.com/neurotracee/pdf-privacy-masker/raw/main/update-manifest.json"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
