# git-commit-std

> 一个轻量级的 Git 提交信息规范化 CLI 工具，遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范。

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

## 功能特性

- ✅ **提交信息校验**：检查提交信息是否符合规范
- 🎯 **交互式生成**：引导式生成规范的提交信息
- 📋 **类型清单**：快速查看所有支持的提交类型
- 🔧 **轻量易用**：基于 click，零配置上手
- 🧪 **完整测试**：覆盖核心校验逻辑

## 安装

```bash
# 克隆仓库
git clone https://github.com/5bpff2842w-gif/git-commit-std.git
cd git-commit-std

# 从源码安装
pip install -e .

# 或直接运行（无需安装）
python -m git_commit_std.main --help
```

## 使用方法

### 1. 校验提交信息

```bash
# 校验指定信息
git-commit-std check "feat(auth): add login page"

# 校验最近一次 git 提交（在 Git 仓库中执行）
git-commit-std check
```

### 2. 交互式生成提交信息

```bash
git-commit-std generate
```

运行后会引导你选择类型、填写作用域和描述，最终生成规范的提交信息，并可选择直接提交。

### 3. 查看所有提交类型

```bash
git-commit-std types
```

## 支持的提交类型

| 类型 | 说明 |
|------|------|
| `feat` | 新功能 |
| `fix` | 修复 bug |
| `docs` | 文档更新 |
| `style` | 代码格式调整 |
| `refactor` | 重构 |
| `perf` | 性能优化 |
| `test` | 增加测试 |
| `chore` | 构建/工具/依赖变动 |
| `ci` | CI 配置变动 |
| `revert` | 回滚提交 |

## 规范格式

```
<type>(<scope>): <subject>

<body>
```

- **type**：必填，从上述类型中选择
- **scope**：可选，影响范围（如模块名）
- **subject**：必填，简短描述，首字母小写，不加句号
- **body**：可选，详细描述

示例：
```
feat(auth): add user login functionality

- implement email/password login
- add token-based authentication
```

## 开发

```bash
# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest

# 运行测试并查看覆盖率
pytest --cov=git_commit_std
```

## 项目结构

```
git-commit-std/
├── src/
│   └── git_commit_std/
│       ├── __init__.py
│       ├── main.py          # CLI 主入口
│       ├── rules.py         # 规范规则定义
│       ├── checker.py       # 校验逻辑
│       └── generator.py     # 交互式生成器
├── tests/
│   └── test_checker.py      # 单元测试
├── examples/
│   └── commit-template.md   # 提交模板示例
├── README.md
├── LICENSE
├── pyproject.toml
├── .gitignore
└── CONTRIBUTING.md
```

## 路线图

- [ ] 支持自定义提交类型配置
- [ ] Git hook 集成（commit-msg 钩子）
- [ ] 批量校验历史提交
- [ ] 支持多语言描述提示
- [ ] pre-commit 插件支持

## 贡献

欢迎提交 Issue 和 Pull Request！请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解贡献流程。

## 许可证

本项目基于 MIT 许可证开源，详见 [LICENSE](LICENSE) 文件。
