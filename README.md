# Meta Muse Code Skills

这是一个面向 **Meta Muse Code** 的公开 Agent Skills 仓库，提供可复用的工作流文档。

> 消费者版 Muse app 不能安装第三方 skills。本仓库仅适用于支持 Agent Skills 的 Muse Code 环境，不是消费者应用的扩展目录。

## 包含的技能

- `pptx-to-markdown`：将 PowerPoint 演示文稿转换为结构化 Markdown，并进行内容核对。
- `php-shared-session-failover-demo`：在隔离环境中演示多节点 PHP 会话共享与故障切换。
- `academic-literature-search`：发现、筛选和核验学术文献，遵守合法访问边界。

## 安装

克隆仓库：

```bash
git clone https://github.com/<组织或用户名>/muse-ai-skills.git
cd muse-ai-skills
```

先校验技能清单：

```bash
muse skills validate .agents/skills
```

安装到当前用户范围：

```bash
muse skills install --scope user .agents/skills
```

## 项目发现

Muse Code 会从项目根目录的 `.agents/skills/` 发现项目级技能。将本仓库的 `.agents/skills` 合并或复制到目标项目根目录后，在该项目中再次运行：

```bash
muse skills validate .agents/skills
```

项目级技能只影响该项目；用户范围安装则可供该用户的兼容项目使用。请以所用 Muse Code 版本的命令帮助为准。

## 使用原则

- 使用前阅读对应 `SKILL.md` 的范围、输入和安全要求。
- 不要将凭据、个人信息或生产环境细节写入演示资料。
- 先在隔离环境验证，再处理可能影响真实服务的工作。

## 贡献

欢迎改进公开、可复现且安全的工作流。提交前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

本仓库采用 [MIT License](LICENSE)。
