# AI 工作交接

## 2026-08-10 官网本地实现

- 目标：为 `Client Memory: Beauty Book` 提供独立、响应式、无需 JavaScript 的产品、隐私和支持页面。
- 页面：`/`、`/privacy/`、`/support/`；公开联系邮箱为 `dylan120liu@gmail.com`，网站版权为 `© 2026 Dylan Liu`。
- 产品事实：iPhone／iOS 17+、本地客户记录、四类专业服务字段、照片、服务绑定 Check-ins、导出/备份/恢复、Free 15 位活跃客户和 Pro 订阅；不声明预约、POS、账号、云同步、分析、广告、自动消息或医疗建议。
- 发布状态：当前只完成本地 `feature/bootstrap-site` 分支。远端仓库、PR、Pages 和公开 URL 尚未创建；公开前必须扫描源码与历史、确认仓库可见性、合并 PR，并匿名验证三个 HTTPS URL。
- 验证：运行 `python3 scripts/validate_site.py` 和 `git diff --check`。
