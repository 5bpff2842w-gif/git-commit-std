"""提交信息校验逻辑"""

import re
from .rules import COMMIT_TYPES, MAX_SUBJECT_LENGTH

COMMIT_PATTERN = re.compile(
    r"^(?P<type>[a-z]+)(\((?P<scope>[a-z0-9_-]+)\))?: (?P<subject>.+)$"
)


def check_commit_message(message: str) -> tuple[bool, list[str]]:
    """校验提交信息是否符合规范，返回 (是否通过, 错误信息列表)"""
    errors = []
    lines = message.strip().split("\n")
    if not lines or not lines[0].strip():
        return False, ["提交信息不能为空"]

    first_line = lines[0]

    # 格式匹配
    match = COMMIT_PATTERN.match(first_line)
    if not match:
        errors.append("格式错误，正确格式：type(scope): 描述 或 type: 描述")
        return False, errors

    commit_type = match.group("type")
    subject = match.group("subject")

    # 类型校验
    if commit_type not in COMMIT_TYPES:
        errors.append(
            f"不支持的类型 '{commit_type}'，可选：{', '.join(COMMIT_TYPES.keys())}"
        )

    # 长度校验
    if len(first_line) > MAX_SUBJECT_LENGTH:
        errors.append(
            f"首行长度不能超过 {MAX_SUBJECT_LENGTH} 字符，当前 {len(first_line)}"
        )

    # 首字母小写检查
    if subject and subject[0].isupper():
        errors.append("描述首字母建议小写")

    # 结尾标点检查
    if subject and subject.endswith((".", "。")):
        errors.append("描述结尾不要加句号")

    return len(errors) == 0, errors
