# AI 工作交接

## 2026-08-10 官网本地实现

- 目标：为 `Client Memory: Beauty Book` 提供独立、响应式、无需 JavaScript 的产品、隐私和支持页面。
- 页面：`/`、`/privacy/`、`/support/`；公开联系邮箱为 `dylan120liu@gmail.com`，网站版权为 `© 2026 Dylan Liu`。
- 产品事实：iPhone／iOS 17+、本地客户记录、四类专业服务字段、照片、服务绑定 Check-ins、导出/备份/恢复、Free 15 位活跃客户和 Pro 订阅；不声明预约、POS、账号、云同步、分析、广告、自动消息或医疗建议。
- 发布状态：当前只完成本地 `feature/bootstrap-site` 分支。远端仓库、PR、Pages 和公开 URL 尚未创建；公开前必须扫描源码与历史、确认仓库可见性、合并 PR，并匿名验证三个 HTTPS URL。
- 验证：运行 `python3 scripts/validate_site.py` 和 `git diff --check`。

## 2026-08-10 GitHub Pages 正式发布

- 仓库：`https://github.com/dylan120/beauty-client-book-site`，Public，默认分支 `main`。
- GitHub Flow：功能提交 `8c3f33fd567cdb0a2e21582cb7ccb5a6041969d8` 通过 [PR #1](https://github.com/dylan120/beauty-client-book-site/pull/1) 合并；合并提交为 `cbded83184c8f3a3ef28a3a43334428484ddd4b1`。
- Pages：从 `main` 的 `/` 发布，HTTPS enforced；Pages build `1142896259` 状态为 `built`，部署提交为上述合并提交。
- 正式 URL：Marketing `https://dylan120.github.io/beauty-client-book-site/`、Privacy `https://dylan120.github.io/beauty-client-book-site/privacy/`、Support `https://dylan120.github.io/beauty-client-book-site/support/`。三个地址均经匿名 `curl -L` 验证为 HTTP 200，并复核 App 名称、`dylan120liu@gmail.com` 与 `© 2026 Dylan Liu`。
- 公开前安全检查：`scripts/validate_site.py` 与定向凭据、私钥、证书、profile、绝对路径、占位符扫描通过；公开源码未包含 App 构建制品、客户资料或开发者凭据。
