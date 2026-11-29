"""崩溃提示的回归：别把「正常关掉」当成崩溃。

真实反馈：程序明明是自己退出的，下次一开就弹「上次运行好像崩溃过，要不要看日志」。
原因是最早的判定太粗——只要上一次会话最后一行不是「程序正常退出」就判崩溃，
于是关控制台窗口、任务管理器结束进程、关机、系统清理后台，全都被当成崩溃。

现在的口径（与安卓端一致）：崩溃 = 上一会话的日志里真的写了 FATAL（未捕获异常）。
静默死掉（被强杀、断电）不再提示——那本来也不需要用户去看日志。

另外同一个崩溃只提示一次：提示过后把会话 id 记进设置，刷新页面 / 重开都不再弹。

跑法：python dev/test_crash_detect.py
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def _line(sid, level, msg):
    return "[2026-11-29 10:00:00.000] [%s] [%s] %s\n" % (sid, level, msg)


def _detect(tmp, lines):
    """在子进程里跑一次 init(base_dir=tmp)，读回检测结果（模块状态是全局的）。"""
    log_dir = os.path.join(tmp, "logs")
    os.makedirs(log_dir, exist_ok=True)
    day = time.strftime("%Y-%m-%d")
    with open(os.path.join(log_dir, day + ".log"), "w", encoding="utf-8") as f:
        f.writelines(lines)
    code = (
        "import sys; sys.path.insert(0, %r)\n"
        "import pdfmask_log as L\n"
        "L.init('测试', '0.0.1', base_dir=%r)\n"
        "print(L.prev_crashed(), L.prev_session())\n" % (ROOT, tmp)
    )
    out = subprocess.run([sys.executable, "-c", code], capture_output=True,
                         text=True, encoding="utf-8", errors="replace")
    parts = (out.stdout or "").strip().split()
    if len(parts) != 2:
        raise AssertionError("子进程没给出结果：%r / %r" % (out.stdout, out.stderr))
    return parts[0] == "True", parts[1]


class DetectTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="pmcrash-")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_clean_exit_is_not_crash(self):
        crashed, _ = _detect(self.tmp, [
            _line("aaaaaaaa", "INFO", "启动 测试 v0.0.1"),
            _line("aaaaaaaa", "INFO", "程序正常退出"),
        ])
        self.assertFalse(crashed)

    def test_killed_session_is_not_crash(self):
        """被强杀 / 关控制台 / 关机：没有收尾行，但也没有异常——不算崩溃。"""
        crashed, _ = _detect(self.tmp, [
            _line("bbbbbbbb", "INFO", "启动 测试 v0.0.1"),
            _line("bbbbbbbb", "INFO", "已导入 PDF，共 2 页"),
        ])
        self.assertFalse(crashed)

    def test_uncaught_exception_is_crash(self):
        crashed, sid = _detect(self.tmp, [
            _line("cccccccc", "INFO", "启动 测试 v0.0.1"),
            _line("cccccccc", "FATAL", "未捕获异常: Traceback ..."),
        ])
        self.assertTrue(crashed)
        self.assertEqual(sid, "cccccccc")

    def test_only_last_session_counts(self):
        """前面崩过一次、最后这次好好退出了：不该再提醒。"""
        crashed, _ = _detect(self.tmp, [
            _line("dddddddd", "FATAL", "未捕获异常: boom"),
            _line("eeeeeeee", "INFO", "启动 测试 v0.0.1"),
            _line("eeeeeeee", "INFO", "程序正常退出"),
        ])
        self.assertFalse(crashed)

    def test_error_level_is_not_crash(self):
        """ERROR 只是「某一步失败了」，程序还活着，不能当崩溃。"""
        crashed, _ = _detect(self.tmp, [
            _line("ffffffff", "INFO", "启动 测试 v0.0.1"),
            _line("ffffffff", "ERROR", "异常@打码导出: 磁盘满了"),
            _line("ffffffff", "INFO", "程序正常退出"),
        ])
        self.assertFalse(crashed)


class OnceOnlyTest(unittest.TestCase):
    """提示过一次就不再打扰：/api/logs/meta + /api/logs/crash_seen。"""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="pmseen-")
        appdir = os.path.join(self.tmp, "PDF隐私打码工具")
        logs = os.path.join(appdir, "logs")
        os.makedirs(logs)
        day = time.strftime("%Y-%m-%d")
        with open(os.path.join(logs, day + ".log"), "w", encoding="utf-8") as f:
            f.writelines([
                _line("11111111", "INFO", "启动 测试 v0.0.1"),
                _line("11111111", "FATAL", "未捕获异常: boom"),
            ])
        env = dict(os.environ)
        env["APPDATA"] = self.tmp          # 设置文件与日志都落在临时目录
        env["PDFMASK_NO_OPEN"] = "1"
        env.pop("PYTHONPATH", None)
        self.proc = subprocess.Popen([sys.executable, os.path.join(ROOT, "pdfmask.py")],
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                     text=True, env=env)
        first = self.proc.stdout.readline()
        m = re.search(r"127\.0\.0\.1:(\d+)/\?t=(\w+)", first or "")
        if not m:
            self.proc.kill()
            raise AssertionError("服务没起来：%r" % first)
        self.base = "http://127.0.0.1:%s" % m.group(1)
        page = urllib.request.urlopen(self.base + "/?t=" + m.group(2), timeout=15).read().decode()
        self.token = re.search(r"TOKEN\s*=\s*[\"']([0-9a-f]{32})", page).group(1)

    def tearDown(self):
        try:
            self.proc.kill()
            self.proc.stdout.close()
        except Exception:
            pass
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _meta(self):
        req = urllib.request.Request(self.base + "/api/logs/meta",
                                     headers={"X-Token": self.token})
        return json.load(urllib.request.urlopen(req, timeout=15))

    def _seen(self, sid):
        body = json.dumps({"session": sid}).encode()
        req = urllib.request.Request(self.base + "/api/logs/crash_seen", data=body,
                                     method="POST",
                                     headers={"X-Token": self.token,
                                              "Content-Type": "application/json"})
        return json.load(urllib.request.urlopen(req, timeout=15))

    def test_prompt_once_then_quiet(self):
        meta = self._meta()
        self.assertTrue(meta["prevCrashed"], meta)
        self.assertEqual(meta["prevSession"], "11111111")
        self.assertTrue(self._seen(meta["prevSession"])["ok"])
        self.assertFalse(self._meta()["prevCrashed"], "提示过一次后不该再弹")
        # 设置文件里要真的记下来，重开程序也不会再弹
        with open(os.path.join(self.tmp, "PDF隐私打码工具", "settings.json"),
                  encoding="utf-8") as f:
            self.assertEqual(json.load(f)["crashSeen"], "11111111")


if __name__ == "__main__":
    unittest.main(verbosity=2)
