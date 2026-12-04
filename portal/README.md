# Jianghu Town Huanglongfu 发行门户

两个预览入口位于 preview-global/index.html、preview-cn/index.html。共用素材在 assets，build.py 以 Python 3.9+ 生成英文、简体、繁体静态页面。修改素材后重新生成两个区域并验收。Steam 入口在公开前使用 STEAM_PUBLIC = False。

## 国际站与早期原型

Cloudflare Pages 项目 jianghutown 从 feature/bilingual 的 deploy/web 发布国际站，首页默认英文。归档前的生产提交为 e5a5cb41bf4f5e034db7818098840486b2f1d6cc，Pages 部署号为 910f8a3e-0dfc-410a-a79f-5d73faa96412。紧急回退可在该 Pages 项目选择此版本 Rollback。影响范围为此项目绑定的域名。

早期原型的 142 项文件保存在 deploy/classic，与旧站 deploy/web 的 Git 树相同。classic-config/wrangler.json 将这些文件单独部署到 Worker jianghutown-classic，绑定 classic.jianghutown.com。原型与两地门户可独立回滚。初次发布 Worker 版本为 8ddd1821-7702-4fb7-9f7e-2fa09b7ec3f7。原站和子域各使用本来源的浏览器存储，旧存档留在旧来源。

## 大陆站

联通云 nginx 站点目录为 /opt/jianghutown-cn/web/current。从当前站点副本生成三语发布目录的命令为 `python3 build.py cn NEW_DIR --export OLD_DIR`。新旧文件发生冲突时生成器会中止。国际与大陆的试玩入口都链接 https://classic.jianghutown.com/ 。大陆站保留 ICP、公网安备与主体页脚。切换目录后复核三语言首页、静态资源及 HTTPS，通过备份或原目录回退。
