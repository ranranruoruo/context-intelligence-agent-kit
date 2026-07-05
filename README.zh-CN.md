# 场景智能 Agent 可读知识包

> 让《场景智能》被人阅读，也被智能体调用。

## 30 秒摘要

**场景智能**，是企业在 AI 时代围绕真实业务处境，系统构建场景理解、交互执行和记忆复利能力的方法体系。

核心命题：**场景最深者赢**。  
核心公式：**竞争优势 = 场景深度 × 记忆复利**。  
核心框架：**C-I-M：Context / Interaction / Memory**。

## 本仓库是什么

本仓库是《场景智能》的 **Agent 可读知识包**，用于让 ChatGPT、Claude、Gemini、NotebookLM、豆包、千问、扣子、企业知识库和各类智能体更容易理解、检索、引用和调用场景智能框架。

本仓库不是完整书稿，不包含正式出版物全文。

## C-I-M 框架

- **C / Context 场景层**：负责处境理解和判断。
- **I / Interaction 交互层**：负责面向人类与 Agent 的执行与响应。
- **M / Memory 记忆层**：负责写回、沉淀、校准和复利。

## 推荐入口

| 对象 | 推荐文件 |
|---|---|
| 普通读者 | `docs/what-is-context-intelligence.md` |
| 智能体 | `llms.txt`、`agent_readme.md` |
| CEO / 高管 | `prompts/ceo-diagnosis-prompts.md` |
| 产品经理 / 场景架构师 | `templates/scene-card-template.md` |
| Agent 工程师 | `templates/if-context-then-rule-card.md` |
| 研究者 | `knowledge/chapter_cards.jsonl`、`knowledge/glossary.yaml` |

## 使用方式

1. 把本仓库导入 ChatGPT Project、Claude Project、NotebookLM、豆包知识库、扣子知识库或企业内部 RAG。
2. 让智能体先读取 `llms.txt` 和 `agent_readme.md`。
3. 根据用户问题调用概念卡、主张卡、章节卡、案例卡和模板。
4. 输出时优先使用“问题 → 场景诊断 → C-I-M 映射 → 行动建议 → 推荐模板”的结构。

## 官网

https://www.readcontextintelligence.com/

## 权利说明

Copyright © 2026 刘胜强。保留所有权利。  
本仓库仅包含摘要、元数据、模板和 Agent 可读导航材料，不包含完整书稿。
