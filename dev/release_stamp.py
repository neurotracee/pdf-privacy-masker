#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Release 正文的发布时间标注（统一规则，两端同一套）。

规则（2026-12-02 定，以后每次发版都遵守）：
  - 默认：精确到日，2026/11/30
  - 同一天第二、第三次发版：精确到时，2026/11/18 19时
  - 同一小时连发两个版：精确到分，2026/11/18 19:58
  - 历史找不到、无法确认发布时间：尽可能精确到日

一律用北京时间（UTC+8）。时间取「该版本发布当时」，不是正文最后修改时间——
这样即使事后补写/修正 Release 正文，读者看到的仍是版本真实发布时间，
不会因为编辑历史 Release 而把版本号搞混。

用法（在 publish_github_release.py 里）：
    from release_stamp import stamp_body
    body = stamp_body(body, tag, releases)   # releases 为 GitHub /releases 列表
"""
import re
from datetime import datetime, timedelta, timezone

TZ = timezone(timedelta(hours=8))
# 旧前缀：项目早期偶尔写成「该站于…」「发布于…」等；这里只认本工具统一格式，避免误删正文。
PREFIX = re.compile(r'^\*\*发布时间：[^*]+\*\*\s*[｜|]?\s*', re.M)

# 正文末尾统一收口：中英各一句「返回 README」，并给完整链接。
# 2026-12-04 定，以后每次发版都带。理由：Release 页是常被抓取的高频页，
# 末尾给一条明确的 README 链接，等于多一个稳定入口；成本为零，无副作用。
# Gitee 侧由 sync_gitee_releases.py 把 GitHub 链接替换成 Gitee 自己的 README。
README_URL = "https://github.com/neurotracee/pdf-privacy-masker/blob/main/README.md"
FOOTER_MARK = "想从头看这个项目"


def readme_footer(url=README_URL):
    """稿件末尾的「返回 README」块（中英各一句）。"""
    return ('---\n\n'
            '**%s？** 点击返回 [README](%s)。\n\n'
            '**Start from the top?** Back to the [README](%s).\n'
            % (FOOTER_MARK, url, url))


def with_readme_footer(body, url=README_URL):
    """幂等追加：已经有这块就不再重复加。"""
    body = (body or '').replace('\r\n', '\n').rstrip()
    if FOOTER_MARK in body or 'Back to the [README]' in body:
        return body + '\n'
    return body + '\n\n' + readme_footer(url)


def beijing(value=None):
    """把 ISO 时间串或 datetime 转成北京时间；value=None 取当前时刻。"""
    if value is None:
        return datetime.now(TZ)
    if isinstance(value, datetime):
        dt = value
    else:
        dt = datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(TZ)


def label_for(when, releases, tag=None):
    """按规则算标注文字。releases 里每条需有 published_at / created_at。"""
    when = beijing(when)
    times = []
    for r in releases or []:
        raw = r.get('published_at') or r.get('created_at')
        if not raw:
            continue
        # 正在发布的这一版若已存在于列表里，不要把自己算成「同日另一版」
        if tag and r.get('tag_name') == tag:
            continue
        times.append(beijing(raw))
    same_day = sum(1 for t in times if t.date() == when.date())
    same_hour = sum(1 for t in times
                    if t.date() == when.date() and t.hour == when.hour)
    if same_hour >= 1:
        return '%d/%d/%d %02d:%02d' % (when.year, when.month, when.day, when.hour, when.minute)
    if same_day >= 1:
        return '%d/%d/%d %d时' % (when.year, when.month, when.day, when.hour)
    return '%d/%d/%d' % (when.year, when.month, when.day)


def stamp_body(body, tag, releases, when=None, existing_body=None):
    """给正文加发布时间前缀（幂等：已有前缀先剥掉，不会叠两层）。

    existing_body：更新已有 Release 时传入线上旧正文，沿用它的发布时间——
    重发/改正文不该把「发布时间」刷成今天，否则版本号会被看乱。
    """
    body = (body or '').replace('\r\n', '\n')
    body = PREFIX.sub('', body).lstrip('\n')
    label = None
    if existing_body:
        m = PREFIX.search(existing_body.replace('\r\n', '\n'))
        if m:
            label = m.group(0).split('**')[1].replace('发布时间：', '', 1)
    if not label:
        label = label_for(when, releases, tag)
    return '**发布时间：%s** ｜ %s' % (label, with_readme_footer(body))


if __name__ == '__main__':
    import sys
    print(label_for(sys.argv[1] if len(sys.argv) > 1 else None, []))
