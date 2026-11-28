#!/usr/bin/env python3
"""打印一句问候。改这里，提交一次，你就完成了一次真正的改动。"""

import sys


def greet(name: str = "GitHub") -> str:
    return f"你好，{name}！欢迎来到 GitHub。"


def greet_all(names: list[str]) -> str:
    return "\n".join(greet(n) for n in names)


if __name__ == "__main__":
    who = sys.argv[1:] or ["GitHub"]
    print(greet_all(who))
