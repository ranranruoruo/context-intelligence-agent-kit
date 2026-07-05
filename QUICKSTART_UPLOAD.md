# GitHub 上传快速指南

我无法在没有你的 GitHub 授权的情况下直接创建远程仓库。你可以用下面两种方式上传。

## 方式 A：GitHub 网页上传

1. 打开 GitHub。
2. 点击 New repository。
3. 仓库名建议：`context-intelligence-agent-kit`。
4. 选择 Public 或 Private。
5. 不要勾选自动创建 README。
6. 创建仓库后，点击 Upload files。
7. 上传本仓库全部文件。
8. Commit。

## 方式 B：命令行上传

先安装 GitHub CLI 并登录：

```bash
gh auth login
```

进入本文件夹后执行：

```bash
bash scripts/publish_to_github.sh <你的GitHub用户名或组织名> context-intelligence-agent-kit
```

## 推荐仓库描述

```text
Agent-readable knowledge kit for Context Intelligence and the C-I-M Framework.
```

## 推荐 Topics

```text
context-intelligence, cim-framework, agent-experience, context-engineering, ai-agents, knowledge-management, cx, ax, caas
```
