# 盘口世界观察手记（只读版）

试用“盘口世界”（一个自用的盘口三维查看器）时的引导：可用性清单、观看路线、去哪些时刻看、容易看错的地方、价差等新图形要先想清楚的问题。

这是只读版。勾选清单和观察记录在另一份私有页面里做，这里不保存任何记录；配色、字号和上次停在哪一页只记在本机浏览器里。

纯静态页面：`index.html` 包含全部内容和脚本。

## 在 iPhone 上使用

用 Safari 打开网址 → 分享 → 添加到主屏幕。打开过一次后可以离线阅读（`sw.js` 缓存页面和用到的字体分块）。

## 修改

`index.html` 由另一处的源文件生成（`crypto-research/terrain/guide/pankou-guide.html`，运行 `python3 build_public.py`），不要直接手改。改完后把 `sw.js` 里的 `CACHE` 版本号加一，再推送到 main，GitHub Actions 会自动发布。图标由 `tools/icons.py` 生成。

## 素材与许可

- 字体：[霞鹜文楷 GB 屏幕阅读版](https://github.com/lxgw/LxgwWenKai-Screen)（SIL OFL 1.1），网页分包来自 [lxgw-wenkai-screen-web](https://github.com/CMBill/lxgw-wenkai-screen-web)。许可证见 `licenses/`。
