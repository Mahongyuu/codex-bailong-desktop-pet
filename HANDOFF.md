当前公开候选 v1.9.0。累计改动见 docs/releases/v1.9.0.md。

v1.12.2：修复新版 Codex 启用 secret_auth_storage 与 refresh_token 轮换后多账户切号覆盖有效 auth.json 导致掉登陆的问题；改为官方隔离 app-server 验活、live 凭据同步、失败拒绝切换与完整停启 Codex，并合入 macOS 浏览器选择与更新代理。详见维护与防错规范「新版 Codex 凭据与切号（2026-12-24）」及 docs/releases/v1.12.2.md。
