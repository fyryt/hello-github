#!/usr/bin/env python3
"""greet.py 的单元测试。用标准库 unittest，不装任何依赖。"""

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from greet import greet, greet_all


class TestGreet(unittest.TestCase):
    def test_默认问候(self):
        self.assertEqual(greet(), "你好，GitHub！欢迎来到 GitHub。")

    def test_指定名字(self):
        self.assertEqual(greet("小明"), "你好，小明！欢迎来到 GitHub。")

    def test_多个名字(self):
        out = greet_all(["小明", "小红"])
        self.assertEqual(out.splitlines(), [
            "你好，小明！欢迎来到 GitHub。",
            "你好，小红！欢迎来到 GitHub。",
        ])

    def test_没人时也不炸(self):
        self.assertEqual(greet_all([]), "")


if __name__ == "__main__":
    unittest.main()
