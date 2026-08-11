# 贡献指南

感谢你对 git-commit-std 的关注！欢迎提交 Issue 和 Pull Request。

## 开发环境搭建

```bash
# 克隆仓库
git clone https://github.com/5bpff2842w-gif/git-commit-std.git
cd git-commit-std

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装开发依赖
pip install -e ".[dev]"
```

## 运行测试

```bash
pytest
```

## 提交规范

本项目自身也遵循 Conventional Commits 规范，请使用本工具生成提交信息：

```bash
git-commit-std generate
```

## 提交 PR 流程

1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的更改 (`git commit -m 'feat: add some amazing feature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启一个 Pull Request
