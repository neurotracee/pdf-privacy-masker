#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""发布时间标注回归测试：日 / 时 / 分 三级精度 + 幂等 + 更新保留原时间。"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from release_stamp import stamp_body, label_for


def rel(tag, published):
    return {'tag_name': tag, 'published_at': published}


class TestReleaseStamp(unittest.TestCase):
    def test_day_only(self):
        # 当天只有这一版 -> 精确到日
        self.assertEqual(label_for('2026-11-30T03:11:00Z', [],
                                   'v1.4.10.3'), '2026/11/30')

    def test_hour_precision(self):
        # 当天已有另一版，但不同小时 -> 精确到时（北京时间 19 时）
        others = [rel('v1.4.8.0', '2026-11-18T07:20:00Z')]
        self.assertEqual(label_for('2026-11-18T11:58:00Z', others, 'v1.4.8.2'),
                         '2026/11/18 19时')

    def test_minute_precision(self):
        # 同一小时连发两版 -> 精确到分
        others = [rel('v1.4.8.1', '2026-11-18T11:18:00Z')]
        self.assertEqual(label_for('2026-11-18T11:58:00Z', others, 'v1.4.8.2'),
                         '2026/11/18 19:58')

    def test_self_not_counted(self):
        # 列表里含自己时不能把自己算成同日第二版
        others = [rel('v1.4.10.3', '2026-11-30T03:11:00Z')]
        self.assertEqual(label_for('2026-11-30T03:11:00Z', others, 'v1.4.10.3'),
                         '2026/11/30')

    def test_stamp_idempotent(self):
        body = '# 版本说明\n\n正文。\n'
        once = stamp_body(body, 'v1.4.10.3', [])
        twice = stamp_body(once, 'v1.4.10.3', [])
        self.assertEqual(once, twice)
        self.assertTrue(once.startswith('**发布时间：2026/'))

    def test_update_keeps_old_time(self):
        old = '**发布时间：2026/11/18 19:58** ｜ # 旧版\n'
        new = stamp_body('# 改过的正文\n', 'v1.4.8.2', [], existing_body=old)
        self.assertTrue(new.startswith('**发布时间：2026/11/18 19:58**'))
        self.assertIn('改过的正文', new)


if __name__ == '__main__':
    unittest.main(verbosity=2)
