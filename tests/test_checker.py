"""单元测试：提交信息校验"""

import pytest
from git_commit_std.checker import check_commit_message


def test_valid_commit_with_scope():
    passed, errors = check_commit_message("feat(auth): add login page")
    assert passed is True
    assert errors == []


def test_valid_commit_without_scope():
    passed, errors = check_commit_message("fix: resolve null pointer in parser")
    assert passed is True
    assert errors == []


def test_invalid_format():
    passed, errors = check_commit_message("added new feature")
    assert passed is False
    assert "格式错误" in errors[0]


def test_unknown_type():
    passed, errors = check_commit_message("unknown: some change")
    assert passed is False
    assert any("不支持的类型" in e for e in errors)


def test_too_long_subject():
    long_msg = "feat: " + "a" * 80
    passed, errors = check_commit_message(long_msg)
    assert passed is False
    assert any("长度不能超过" in e for e in errors)


def test_uppercase_subject():
    passed, errors = check_commit_message("feat: Add login page")
    assert passed is False
    assert any("首字母建议小写" in e for e in errors)


def test_trailing_period():
    passed, errors = check_commit_message("feat: add login page.")
    assert passed is False
    assert any("结尾不要加句号" in e for e in errors)


def test_empty_message():
    passed, errors = check_commit_message("")
    assert passed is False
    assert "不能为空" in errors[0]
