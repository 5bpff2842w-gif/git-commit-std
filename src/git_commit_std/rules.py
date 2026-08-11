"""Conventional Commits 规则定义"""

COMMIT_TYPES = {
    "feat": "新功能（feature）",
    "fix": "修复bug",
    "docs": "文档更新",
    "style": "代码格式调整（不影响代码运行）",
    "refactor": "重构（既不新增功能也不修bug）",
    "perf": "性能优化",
    "test": "增加测试",
    "chore": "构建/工具/依赖等辅助工具变动",
    "ci": "CI配置变动",
    "revert": "回滚提交",
}

# 提交信息格式：type(scope): subject
# 例：feat(auth): add login page
MAX_SUBJECT_LENGTH = 72
