---
AIGC:
    ContentProducer: Minimax Agent AI
    ContentPropagator: Minimax Agent AI
    Label: AIGC
    ProduceID: "00000000000000000000000000000000"
    PropagateID: "00000000000000000000000000000000"
    ReservedCode1: 304502202ac967540a60f34b2186ed7b9eec91b8aaab5ca9f461a4a2fd9a4e15d20f81b8022100c6f0fda24a34a7d53207c05ecf86f18d27dc298af0c54b9079262f5595087469
    ReservedCode2: 30440220186570b7a3fbddcf26651da17afdfa5e98aac77663ccfc2673c51a9d90550cfc0220397960c638ccc56774ca13d29b5f26ae3650b889a53f491f00cc706964c4bac2
---

# 松江数字政务每日简报

一个全自动抓取更新的政务简报网页，每天自动从各政府网站抓取最新数据。

## 功能特点

- **全自动抓取**：每天自动从各政府官方网站抓取最新动态
- **三大板块**：
  - 司局动态（国家数据局、上海市数据局、上海16个区数据局）
  - 数字出海（全国动态 + 松江思路推荐）
  - 松江要闻（重大项目、委办动态、街镇联播）
- **一键跳转**：每条新闻都可点击跳转到原始链接
- **自动部署**：GitHub Actions 每天自动更新

## 技术架构

- **前端**：HTML + CSS + JavaScript（从 JSON 加载数据）
- **后端**：Python 爬虫（BeautifulSoup + Requests）
- **部署**：GitHub Pages + GitHub Actions

## 部署到 GitHub Pages

1. 将代码推送到 GitHub 仓库
2. 进入仓库 Settings -> Pages
3. Source 选择 "Deploy from a branch"
4. Branch 选择 "gh-pages" 和 "/(root)"
5. 点击 Save

或者启用 GitHub Actions 自动部署：

1. 进入仓库 Settings -> Pages
2. Source 选择 "GitHub Actions"
3. 工作流会自动运行

## 手动更新数据

```bash
# 安装依赖
pip install requests beautifulsoup4 lxml

# 运行爬虫
python scrape.py
```

## 自定义数据

可以直接编辑 `data.json` 文件来手动添加或修改内容。

## 注意事项

- 爬虫可能受到目标网站反爬措施影响
- 建议遵守目标网站的 robots.txt 规定
- 如有问题，请手动编辑 data.json
