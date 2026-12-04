# Jianghu Town Huanglongfu 官网

解压完整目录后，双击 `preview-global/index.html` 或 `preview-cn/index.html`。两个预览各有三个独立语言页面，可离线切换和播放视频。根目录的 Python 3.9+ 生成器和 assets 是共用源码。网页使用 10 张原实机截图、18 秒原预告的同内容 Web 压缩版、夕阳 Library Hero 无字裁切及 14 名 NPC 的官设立绘与品牌群像。

## 部署归属和当前状态

2026-12-04 实测两个根域均返回 200。国际站仍直接提供 Ren’Py 播放器。GitHub `gabrielwong1019/jianghu-town-huanglongfu` 的 `feature/bilingual` 当日查询头为 `e5a5cb41bf4f5e034db7818098840486b2f1d6cc`，其 `deploy/web/index.html` 与公网响应 SHA256 同为 `a2753085668ee0d5fc263268cce3c87501a561be3187df98bf00770c8000156f`。历史部署记录将该目录映射至 Cloudflare Pages 项目 `jianghutown`，无构建命令。此次未登录 Cloudflare 控制台。

大陆站根页仍为 Coming Soon 介绍、备案链接和全球试玩外链，首页 SHA256 为 `7d706948b2d6cfb513e31060dd13f0df87cda5c04eaf8625641f2e9131d95587`。历史部署记录与本机运维脚本均指向 nginx 的 `/opt/jianghutown-cn/web/current`。早期介绍页源码快照位于 `mumaotech/jianghu-town-huanglongfu-dev/web_discovery`。此次未登录服务器。现网域名、DNS、备案、旧游戏资源及生产分支均未由官网生成器更改。

预览 CTA 使用现行国际站根播放器。生产包 CTA 指向原域同级 `/early-prototype.html`。Steam 公开 appdetails 当前返回 `success:false`。默认仅显示 Coming Soon 状态；待确认公开商店页后将 build.py 的 `STEAM_PUBLIC` 改为 True 再生成，即可激活预置的 AppID 5794260 链接。

## 发布准备

1. 取得当前国际站完整 deploy/web 和大陆站静态目录的只读快照，保留一份原样备份。运行生成器时给它新输出路径。生成器将现有文件复制到输出，在副本中保留运行时、about、robots 与原站索引记录。
2. 分别执行 `python3 build.py com /tmp/jth-global-release --export /path/to/deploy/web` 和 `python3 build.py cn /tmp/jth-cn-release --export /path/to/cn-snapshot`。不带 --export 时仅输出预览，预览文件夹仅供本地浏览。
3. 用 Cloudflare 预览部署验证完整国际站产物，在同源 `/early-prototype.html` 启动游戏，实测脚本、game.zip、浏览器已有存档读写与 service worker。播放器 HTML 与原首页字节相同，资源仍从根路径加载。先发布、验收国际站，再切换大陆站外链。当前完整线上游戏加载和存档回归待预发布验证。
4. 核对 CN 页公司全称、备案号、图标、外链及当前区域配置。保留 nginx 配置，在获得发布授权后将 CN 目录切换到验收通过的副本。生产回退用原 Pages 部署及 nginx 原目录。未执行 DNS、ICP备案或公安备案操作。
5. 技术检查已覆盖两站 × 三种语言 × 390/1440px 的 Chrome 页面，验证14名角色、10张实机图、图片均可解码及无水平溢出。桌面和手机首屏见 previews。生产覆盖流程另用真实首页和最小运行资源夹具测试，验证原播放器及旧资源保留、可回滚输入和 sitemap 合并。门户预告片 6,954,373 字节，Steam 原片保存在独立上传包。
