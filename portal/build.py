"""Build localized static pages using Python 3. No network access required."""
import argparse
import shutil
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LANGS = {"en": "en", "sc": "zh-Hans", "tc": "zh-Hant"}
NATIVE = {"en": "English", "sc": "简体", "tc": "繁體"}
TITLE = "Jianghu Town Huanglongfu"
LOCAL = ["江湖小镇之凰龙府", "江湖小镇之凰龙府", "江湖小鎮之凰龍府"]
TEXT = {
    "town": ["Kai’an Town","开庵镇","開庵鎮"],
    "cast": ["Faces of the town","镇中人物","鎮中人物"],
    "media": ["Gameplay","实机影像","實機影像"],
    "world": ["On foot through Kai’an Town","走进开庵镇","走進開庵鎮"],
    "intro": ["Street signs hang beneath the eaves of Changfeng Tower. Beyond the southern gate, fields give way to a hamlet. North of town, a mountain path climbs to the stone steps of Fenglei Temple.","长风楼檐下挂着招牌。往南出城，沿田埂能走到小村；往北上山，山路一直通到风雷观前的石阶。","長風樓簷下掛著招牌。往南出城，沿田埂能走到小村；往北上山，山路一直通到風雷觀前的石階。"],
    "explore": ["Explore the town","探索开庵镇","探索開庵鎮"],
    "steam": ["Steam · Coming Soon","Steam · 即将推出","Steam · 即將推出"],
    "legend": ["Feihong Inn & Fuling Clinic","飞鸿驿站与茯苓医馆","飛鴻驛站與茯苓醫館"],
    "tour": ["A walk through the 3D build","开庵镇实机巡游","開庵鎮實機巡遊"],
    "dev": ["In development","3D 开发进展","3D 開發進展"],
    "now": ["The current 3D build includes town and countryside exploration, a tea errand and overnight stays. A longer story about the people of Kai’an Town is planned for the first volume.","当前 3D 版本可探索镇内与城郊，体验《茶歇口信》和耳房留宿。第一卷规划将沿着这些街巷，继续讲住在这里的人与人之间的故事。","當前 3D 版本可探索鎮內與城郊，體驗《茶歇口信》和耳房留宿。第一卷規劃將沿著這些街巷，繼續講住在這裡的人與人之間的故事。"],
    "proto": ["Early 2D prototype","早期 2D 原型","早期 2D 原型"],
    "protoDesc": ["Visit an earlier telling of the town in the Ren’Py visual novel prototype, playable in a browser.","在浏览器中打开早期 Ren’Py 视觉小说试玩，体验开庵镇的另一段故事。","在瀏覽器中打開早期 Ren’Py 視覺小說試玩，體驗開庵鎮的另一段故事。"],
    "play": ["Play the prototype","进入原型试玩","進入原型試玩"],
    "company": ["Developed and published by Mumao Tech","开发与发行 · Mumao Tech","開發與發行 · Mumao Tech"],
    "skip": ["Skip to content","跳到正文","跳到正文"],
}
NAMES = ["Guo Luping","Fang Heming","Zhou Erdan","Lu Tiankuo","Wei San’er","Fang Ruiniang","Gu Ling","Xu Chunxiang","Cheng Mingzhu","Chen Sumei","Tantai Qingliu","Li Mo","Shen Yun","Shen Xingchen"]
SC = "郭路平 方鹤鸣 周二蛋 鲁天阔 魏三儿 方瑞娘 顾绫 徐春香 程明珠 陈素梅 澹台青柳 李默 沈云 沈星辰".split()
TC = "郭路平 方鶴鳴 周二蛋 魯天闊 魏三兒 方瑞娘 顧綾 徐春香 程明珠 陳素梅 澹台青柳 李默 沈雲 沈星辰".split()
ROLES = [
"Station steward|Postmaster and scribe|Head groom|Courier captain|Guest liaison|Inn cook|Inn hand|Physician and clinic proprietor|Clinic steward|Acupuncturist|Herbalist|Night watchman|Herb gatherer|Clinic apprentice".split("|"),
"驿站总管 驿丞文书 马夫长 信差队长 外事接待 驿站厨娘 驿站杂役 医馆掌柜兼郎中 医馆总管 针灸医师 药师 守夜巡逻 杂役采药 医馆学徒".split(),
"驛站總管 驛丞文書 馬夫長 信差隊長 外事接待 驛站廚娘 驛站雜役 醫館掌櫃兼郎中 醫館總管 針灸醫師 藥師 守夜巡邏 雜役採藥 醫館學徒".split()]
SHOTS = ["Changfeng Tower|Market street|From the ramparts|The hamlet|Mountain path|Riverbank|Fields|Courtyard|City gate|Tea errand".split("|"),"长风楼 街市 城头 小村 山路 河岸 田间 庭院 城门 茶歇口信".split(),"長風樓 街市 城頭 小村 山路 河岸 田間 庭院 城門 茶歇口信".split()]
STEAM_PUBLIC = False
STEAM = "https://store.steampowered.com/app/5794260/"

def page(locale, region, slug, mapping, player):
    i = list(LANGS).index(locale)
    t = lambda key: TEXT[key][i]
    origin = "https://jianghutown." + region
    prefix = "../" if slug else ""
    asset = prefix + "assets/"
    canonical = origin + "/" + slug
    nav = "".join(f'<a href="#{anchor}">{t(label)}</a>' for anchor,label in (("town","town"),("people","cast"),("media","media")))
    languages = "".join(f'<a lang="{LANGS[k]}" hreflang="{LANGS[k]}" href="{prefix}{v}index.html" '+('aria-current="page"' if k == locale else '')+f'>{NATIVE[k]}</a>' for k,v in mapping.items())
    alternate = "".join(f'<link rel="alternate" hreflang="{LANGS[k]}" href="{origin}/{v}">' for k,v in mapping.items())
    desc = (ROOT / f"short-{locale}.txt").read_text().strip()
    names = [NAMES,SC,TC][i]
    cards = "".join(f'<figure><img loading="lazy" width="390" height="585" src="{asset}portraits/PERSON_MAIN_{idx:03}.webp" alt=""><figcaption>{name}<small>{ROLES[i][idx-1]}</small></figcaption></figure>' for idx,name in enumerate(names,1))
    frames = "".join(f'<figure><a href="{asset}scene/{file.name}"><img loading="lazy" width="1920" height="1080" src="{asset}scene/{file.name}" alt="{label}"></a><figcaption>{label}</figcaption></figure>' for file,label in zip(sorted((ROOT/"assets/scene").glob("*.jpg")),SHOTS[i]))
    compliance = ""
    if region == "cn":
        compliance = f'<div class="compliance">澄迈县沐茂数字科技有限公司　<a href="https://beian.miit.gov.cn/">琼ICP备2026014337号-3</a>　<a href="https://beian.mps.gov.cn/#/query/webSearch?code=46902302000948"><img src="{asset}police.png" width="18" height="20" alt=""> 琼公网安备46902302000948号</a></div>'
    steam_action = (f'<a class="action primary" href="{STEAM}">{t("steam")} ↗</a>'
                    if STEAM_PUBLIC else f'<span class="action pending" aria-disabled="true">{t("steam")}</span>')
    title = TITLE if i == 0 else LOCAL[i] + " | " + TITLE
    return f"""<!doctype html>
<html lang="{LANGS[locale]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="{canonical}">{alternate}
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{escape(desc)}"><meta property="og:image" content="{origin}/assets/sunset.webp"><meta property="og:url" content="{canonical}">
<link rel="icon" href="{asset}jth.svg"><link rel="stylesheet" href="{asset}portal.css"></head>
<body><a class="skip" href="#main">{t('skip')}</a><header><a href="#main" aria-label="JTH"><img src="{asset}jth.svg" alt="JTH"></a><nav>{nav}</nav><div class="langs">{languages}</div></header>
<main id="main"><section class="hero"><div class="hero-inner"><img class="hero-logo" src="{asset}jth.svg" alt="JTH"><h1 lang="en">{TITLE}</h1><div class="translation" lang="{'zh-Hant' if i==2 else 'zh-Hans'}">{LOCAL[i]}</div><div class="actions">{steam_action}<a class="action" href="#town">{t('explore')} ↓</a></div></div></section>
<section id="town" class="section split"><article><div class="eyebrow">{t('town')}</div><h2>{t('world')}</h2><p>{desc}</p><br><p>{t('intro')}</p></article><img width="1920" height="1080" loading="lazy" src="{asset}scene/01-changfeng.jpg" alt="{SHOTS[i][0]}"></section>
<section id="people" class="section paper"><div class="eyebrow">{t('legend')}</div><h2>{t('cast')}</h2><img class="ensemble" loading="lazy" width="1700" height="875" src="{asset}jth-fourteen.webp" alt="{t('cast')}"><div class="people">{cards}</div></section>
<section id="media" class="section"><div class="eyebrow">{t('media')}</div><h2>{t('tour')}</h2><video controls playsinline preload="none" aria-label="{t('tour')}" poster="{asset}scene/03-lookout.jpg" src="{asset}scene/Kaian-Town-World-Tour.mp4"></video><div class="gallery">{frames}</div></section>
<section class="section split progress"><article><h2>{t('dev')}</h2><p>{t('now')}</p></article><article><h2>{t('proto')}</h2><p>{t('protoDesc')}</p><div class="actions"><a class="action" href="{player}">{t('play')} ↗</a></div></article></section></main>
<footer><span>{t('company')}</span><a href="https://mumaotech.com/">Mumao Tech ↗</a>{compliance}</footer></body></html>"""


def build(region, output, export):
    default = "en" if region == "com" else "sc"
    mapping = {lang: "" if lang==default else LANGS[lang]+"/" for lang in LANGS}
    if output.exists():
        raise SystemExit("Use a new output directory.")
    player = "https://jianghutown.com/"
    if export:
        if output.resolve().is_relative_to(export.resolve()):
            raise SystemExit("Use an output directory outside the current export.")
        if not (export/"index.html").is_file():
            raise SystemExit("Expected the current web export.")
        if region=="com":
            shell = (export/"index.html").read_text()
            if not all(word in shell for word in ("window.gameZipURL", "renpy.js")):
                raise SystemExit("Expected the original Ren’Py player.")
            for file in ("game.zip","service-worker.js","renpy.js","renpy-pre.js","renpy.wasm","renpy.data","manifest.json"):
                if not (export/file).is_file():
                    raise SystemExit("Incomplete Ren’Py export: " + file)
        elif "琼ICP备2026014337号-3" not in (export/"index.html").read_text():
            raise SystemExit("Expected the current mainland landing page.")
        shutil.copytree(export, output)
        if region=="com":
            if (output/"early-prototype.html").exists():
                raise SystemExit("Early prototype filename already in use.")
            shutil.copy2(export/"index.html",output/"early-prototype.html")
        player = "https://jianghutown.com/early-prototype.html"
    output.mkdir(parents=True,exist_ok=True)
    for path in (ROOT/"assets").rglob("*"):
        if path.is_file():
            target = output/path.relative_to(ROOT)
            if target.exists() and target.read_bytes()!=path.read_bytes():
                raise SystemExit("Asset collision: " + str(target))
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(path,target)
    for locale,slug in mapping.items():
        dest = output/slug/"index.html"
        if slug and dest.exists():
            raise SystemExit("Locale collision: "+str(dest))
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(page(locale,region,slug,mapping,player))
    if export:
        import xml.etree.ElementTree as ET
        namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
        ET.register_namespace("",namespace)
        sitemap = output/"sitemap.xml"
        tree = ET.parse(sitemap) if sitemap.exists() else ET.ElementTree(ET.Element(f"{{{namespace}}}urlset"))
        present = {n.text for n in tree.iter(f"{{{namespace}}}loc")}
        for slug in mapping.values():
            link = "https://jianghutown."+region+"/"+slug
            if link not in present:
                node = ET.SubElement(tree.getroot(),f"{{{namespace}}}url")
                ET.SubElement(node,f"{{{namespace}}}loc").text = link
        tree.write(sitemap,encoding="utf-8",xml_declaration=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("region",choices=("com","cn"))
    parser.add_argument("output",type=Path)
    parser.add_argument("--export",type=Path,help="Full current site export; copy to a new directory and preserve runtime.")
    options = parser.parse_args()
    build(options.region, options.output, options.export)
