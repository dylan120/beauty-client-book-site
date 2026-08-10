# Client Memory: Beauty Book Site

`Client Memory: Beauty Book` 的零依赖静态官网，包含：

- `/`：产品定位、核心功能与 Free/Pro 边界
- `/privacy/`：本地数据、照片、权限、StoreKit 与删除说明
- `/support/`：常见问题、备份恢复、购买恢复与联系支持

## 本地预览

```bash
python3 -m http.server 8080
```

打开 `http://localhost:8080/`。提交或部署前运行：

```bash
python3 scripts/validate_site.py
```

正式仓库目标为 `https://github.com/dylan120/beauty-client-book-site`。必须通过 GitHub Flow 合并到 `main`，配置 GitHub Pages 后匿名验证三个页面。
