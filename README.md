# 动画设计思考 2.2

从原创故事或参考片出发，用动态分镜验证节奏，再对照技术样片并复查成片。

## 架构图

[![动画设计 2.2工作流程](docs/architecture.svg)](docs/architecture.svg)

图示为多镜头新作的主流程。技术路线仅为示例，复杂动作先对比两条可行路线，必要时再试第三条。达到停止条件仍未通过时，保留最佳版本并说明差距。

## 安装

下载仓库 ZIP 并解压，将包含 [SKILL.md](SKILL.md) 的目录命名为 `animation-design-thinking`，保留子目录结构，放入所用工具的技能目录。

| 工具 | 用户技能目录 |
| --- | --- |
| Codex | `~/.codex/skills/` |
| Claude Code | `~/.claude/skills/` |
| WorkBuddy | `~/.workbuddy/skills/` |
| DeepSeek Harness | `~/.dsh/skills/` |

打开新会话，用技能名 `animation-design-thinking` 和具体任务调用。

## 示例

> 做一段两只手交接纸飞机的动画。先用动态分镜验证动作，再试拍最难的交接段，给我样片确认。

[镜头与复测模板](templates/) · [调用示例](references/prompts.md) · [试片与回退](references/decisions.md)

媒体分析工具见 [scripts/media.py](scripts/media.py)。实际渲染和媒体处理取决于本机工具。第三方参考快照保留在 [upstream](references/upstream)，各自的许可文件随原文提供。
