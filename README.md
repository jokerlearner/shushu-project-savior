# 鼠鼠的项目救星

一个用于生成中文项目学习笔记的 Codex Skill。

它会读取软件项目源码，围绕架构、模块职责、Agent 协作、调用链、状态流转、失败恢复和工程取舍，生成带图解的中文学习笔记。目标不是写一份模块清单，而是把项目讲成一篇适合复盘、面试和自学的源码长文。

> 公开品牌名：鼠鼠的项目救星  
> Codex Skill 触发名：`project-assistant`

## 能做什么

- 读取一个真实项目，并基于源码证据写中文学习笔记。
- 解释架构设计、模块边界、Agent 设计、调用链和执行循环。
- 生成 `note.md` 和本地 `assets/` 图片素材。
- 区分两类图：
  - `image2`：用于概念图、类比图、风险图、取舍图、学习型图解。
  - `baoyu-diagram`：用于精确流程图、状态机、调用链、字段流转、模块关系。
- 内置审计脚本，检查笔记结构、图片比例、image2 brief 质量和参考文章结构差异。

## 安装

把仓库里的 `project-assistant/` 目录放到你的 Codex skills 目录：

Windows PowerShell:

```powershell
git clone https://github.com/jokerlearner/shushu-project-savior.git
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.codex\skills" | Out-Null
Copy-Item -Recurse -Force ".\shushu-project-savior\project-assistant" "$env:USERPROFILE\.codex\skills\project-assistant"
```

macOS / Linux:

```bash
git clone https://github.com/jokerlearner/shushu-project-savior.git
mkdir -p ~/.codex/skills
cp -R shushu-project-savior/project-assistant ~/.codex/skills/project-assistant
```

也可以直接下载 `dist/project-assistant.skill`，再按你的 Codex 环境支持的方式安装。

## 使用方式

在 Codex 里让它读取当前项目并写笔记：

```text
[$project-assistant](C:\Users\你\.codex\skills\project-assistant\SKILL.md)
根据这个项目，为我写一篇关于「六个 Agent 是如何协作的」学习笔记，保存到 docs/notes 中。
```

或者直接描述任务：

```text
用 project-assistant 读一下这个项目，解释 Checkpoint 断点恢复怎么实现，里面存了什么，为什么用 PostgreSQL 不用 Redis。
```

## 输出风格

这个 skill 偏向“源码学习笔记”，不是普通项目文档：

- 先从读者困惑切入。
- 用源码证据解释机制。
- 每一张图都要回答一个具体问题。
- 对复杂流程保留关键代码片段，但避免大段贴源码。
- 对 image2 图要求手绘教学图解感：白纸背景、粗黑手写标题、场景隐喻、角色/道具、便签、气泡、箭头、勾叉和项目标签。

## 目录结构

```text
project-assistant/
├── SKILL.md
├── agents/
├── references/
├── scripts/
└── tests/
```

核心文件：

- `SKILL.md`：主工作流和触发规则。
- `references/visual-guide.md`：图像与图解生成规则。
- `references/source-note-standard.md`：源码笔记质量标准。
- `references/source-note-rubric.md`：最终评分维度。
- `scripts/audit_source_note.py`：笔记结构审计。
- `scripts/audit_visual_mix.py`：图片类型比例审计。
- `scripts/audit_image2_briefs.py`：image2 brief 审计。
- `scripts/profile_source_note.py`：和参考笔记做结构画像对比。

## 验证

在仓库根目录运行：

```bash
python -m unittest discover -s project-assistant/tests -p "test_*.py"
```

当前版本测试通过：

```text
Ran 72 tests
OK
```

## 注意

这个 skill 会学习高质量源码学习笔记的表达方法，但不应该复制参考文章原文、原图、水印、固定角色设定或作者身份。生成内容应基于你自己的项目源码证据。

## License

MIT
