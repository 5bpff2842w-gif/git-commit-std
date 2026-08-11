# Git 提交信息模板

## 正确示例

```
feat(auth): add user login functionality

- implement email/password login
- add token-based authentication
- add login form validation
```

```
fix: resolve null pointer exception in data parser

the parser would crash when input contains empty lines
```

```
docs: update installation guide for windows users
```

```
refactor(user): simplify password hashing logic
```

## 错误示例

❌ `Added new feature`（没有 type 前缀）
❌ `FEAT: add login`（type 必须小写）
❌ `fix: Fix the bug.`（描述首字母大写 + 结尾句号）
❌ `feat: add a very long subject line that exceeds seventy two characters limit`（超长）
