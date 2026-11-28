# 我的 Git 笔记

## 每天会用的四个动作

```bash
git status                  # 先看自己改了啥
git add -A                  # 全部放进暂存区
git commit -m "说清改了什么"  # 存一个档
git push                    # 推到 GitHub
```

## 分支与 PR

```bash
git checkout -b fix/typo    # 开分支（改坏了也不污染 main）
git push -u origin fix/typo # 推分支，网页上会提示 Compare & pull request
git checkout main           # 回到主线
git pull                    # 拉别人的最新提交
```

## 三个坑

1. `commit` 只在本地，`push` 才算上云
2. 密码不能用，要用 Personal Access Token
3. 提交信息写「update」等于没写，三个月后自己也看不懂
