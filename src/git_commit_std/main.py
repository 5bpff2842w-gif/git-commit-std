"""CLI 主入口"""

import subprocess
import sys
import click
from .checker import check_commit_message
from .generator import generate_commit_message


@click.group()
def cli():
    """git-commit-std: 规范化 Git 提交信息的轻量 CLI 工具"""
    pass


@cli.command()
@click.argument("message", required=False)
def check(message):
    """校验提交信息是否符合 Conventional Commits 规范"""
    if not message:
        # 尝试从 git 获取最近一次提交信息
        try:
            result = subprocess.run(
                ["git", "log", "-1", "--pretty=%B"],
                capture_output=True,
                text=True,
                check=True,
            )
            message = result.stdout.strip()
            click.echo(f"检测到最近一次提交：\n{message}\n")
        except (subprocess.CalledProcessError, FileNotFoundError):
            click.echo("错误：未提供提交信息，且当前目录不是 Git 仓库")
            sys.exit(1)

    passed, errors = check_commit_message(message)
    if passed:
        click.echo("✅ 提交信息符合规范！")
    else:
        click.echo("❌ 提交信息不符合规范：")
        for err in errors:
            click.echo(f"  - {err}")
        sys.exit(1)


@cli.command()
def generate():
    """交互式生成规范提交信息"""
    message = generate_commit_message()
    click.echo("\n=== 生成的提交信息 ===")
    click.echo(message)
    click.echo("========================")

    if click.confirm("是否直接使用此信息提交？", default=False):
        try:
            subprocess.run(["git", "commit", "-m", message], check=True)
            click.echo("✅ 提交成功！")
        except subprocess.CalledProcessError:
            click.echo("❌ 提交失败，请检查是否有暂存的更改")
            sys.exit(1)


@cli.command()
def types():
    """列出所有支持的提交类型"""
    from .rules import COMMIT_TYPES

    click.echo("支持的提交类型：")
    for t, desc in COMMIT_TYPES.items():
        click.echo(f"  {t:<8} - {desc}")


if __name__ == "__main__":
    cli()
