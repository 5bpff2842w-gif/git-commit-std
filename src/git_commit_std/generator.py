"""交互式提交信息生成器"""

import click
from .rules import COMMIT_TYPES


def generate_commit_message() -> str:
    """交互式引导用户生成规范提交信息"""
    click.echo("=== 生成规范提交信息 ===")

    # 选择类型
    click.echo("\n可选提交类型：")
    for idx, (t, desc) in enumerate(COMMIT_TYPES.items(), 1):
        click.echo(f"  {idx}. {t:<8} - {desc}")

    while True:
        type_idx = click.prompt("\n请输入类型序号", type=int)
        if 1 <= type_idx <= len(COMMIT_TYPES):
            commit_type = list(COMMIT_TYPES.keys())[type_idx - 1]
            break
        click.echo("序号无效，请重新输入")

    # 作用域（可选）
    scope = click.prompt("作用域（可选，直接回车跳过）", default="", show_default=False)

    # 简短描述
    subject = click.prompt("简短描述（50字以内）")

    # 详细描述（可选）
    body = click.prompt("详细描述（可选，直接回车跳过）", default="", show_default=False)

    # 组装
    if scope:
        header = f"{commit_type}({scope}): {subject}"
    else:
        header = f"{commit_type}: {subject}"

    if body:
        return f"{header}\n\n{body}"
    return header
