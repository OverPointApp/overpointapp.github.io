#!/usr/bin/env python3
"""Builds static web pages and sitemap for OverPoint documentation, feedback and release notes.

Reads the localized Markdown sources in docs/ and releases/ across six
languages (en, ko, ja, zh-Hans, fr, de) and writes styled, self-contained HTML
pages under guide/, ophtml/, support/, releases/ and each language directory,
redirect pages at html-format/ and ko/html-format/, 404.html, and sitemap.xml.
Needs only the Python standard library.

    python3 scripts/build-docs.py          build all pages and validate links
    python3 scripts/build-docs.py --check  verify generated pages are up to date
"""
from html import escape
from html.parser import HTMLParser
import json
import pathlib
import posixpath
import re
import struct
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE_ORIGIN = "https://overpoint.app"
LEGACY_ORIGINS = ("https://overpoint.app", "https://overpointapp.github.io")
GH_BLOB_PREFIX = "https://github.com/OverPointApp/overpointapp.github.io/blob/main/"
GH_TREE_PREFIX = "https://github.com/OverPointApp/overpointapp.github.io/tree/main/"
SUPPORT = json.loads((ROOT / "scripts/support.json").read_text(encoding="utf-8"))
CONTACT_EMAIL = "overpoint@overpoint.app"
GOOGLE_TAG_ID = "G-9GKBJZQ5QP"
GOOGLE_TAG_HTML = f"""  <script async src="https://www.googletagmanager.com/gtag/js?id={GOOGLE_TAG_ID}"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', '{GOOGLE_TAG_ID}');
  </script>"""

CODE_LANG_NAMES = {
    "js": "JavaScript",
    "javascript": "JavaScript",
    "html": "HTML",
    "css": "CSS",
    "sh": "Shell",
    "bash": "Shell",
    "shell": "Shell",
    "json": "JSON",
    "text": "Text",
    "txt": "Text",
}

LANGUAGES = ("en", "ko", "ja", "zh-Hans", "fr", "de")


def lang_prefix(lang):
    return "" if lang == "en" else f"{lang}/"


def lang_suffix(lang):
    return ".md" if lang == "en" else f".{lang}.md"


STRINGS = {
    "en": {
        "skip": "Skip to content",
        "nav_label": "Main navigation",
        "features": "Create with AI",
        "guide": "User guide",
        "ophtml": "OPHTML format",
        "ophtml_short": "OPHTML format",
        "releases": "Release notes",
        "all_releases": "All releases",
        "home": "Home",
        "docs_heading": "Documentation",
        "toc_heading": "On this page",
        "lang_name": "English",
        "lang_label": "Language · English",
        "og_locale": "en_US",
        "og_image": "assets/sample-en.jpg",
        "og_alt": "The OverPoint cover with a ring of blue and white blocks and an orange ball",
        "not_found_title": "Page not found",
        "not_found_lead": "The page you’re looking for may have moved or doesn’t exist.",
        "menu": "Menu",
        "contact": "Contact",
        "enlarge": "Enlarge screenshot",
        "close": "Close",
        "copy": "Copy",
        "copied": "Copied",
        "section_link": "Link to section",
        "previous": "Previous",
        "next": "Next",
        "latest": "Latest",
        "read_notes": "Read release notes",
        "download_dmg": "Download DMG",
        "checksum": "SHA-256",
        "releases_title": "Release notes",
        "releases_lead": "Updates, installers, and SHA-256 checksums for OverPoint for Mac.",
        "guide_desc": "User guide to OverPoint: automatic slide creation with AI from topics, PowerPoint, or PDF files, editing HTML slides by hand, and presenting.",
        "format_desc": "OPHTML 1.0 specification for editable, interactive HTML presentations and AI slides in OverPoint.",
        "releases_desc": "OverPoint release notes, installer downloads, and SHA-256 checksums.",
        "keywords": "OverPoint, AI presentation, AI presentation maker, AI slides, AI slide generator, automatic slide creation, PowerPoint, PowerPoint AI, HTML slides, HTML presentation, slides, presentation, AI",
        "screenshot_dialog": "OverPoint screenshot",
        "mac_req": "Apple silicon · macOS 13 or later",
        "privacy": "Privacy",
        "privacy_desc": "How OverPoint handles your presentations locally on your Mac and what minimal anonymous statistics the website and app collect.",
        "license": "License",
        "license_desc": "Software license for OverPoint for Mac, CC BY 4.0 terms for the OPHTML specification, and MIT-0 terms for starter templates.",
    },
    "ko": {
        "skip": "본문으로 건너뛰기",
        "nav_label": "주요 메뉴",
        "features": "AI와 만들기",
        "guide": "사용 설명서",
        "ophtml": "OPHTML 규격",
        "ophtml_short": "OPHTML 규격",
        "releases": "릴리즈 노트",
        "all_releases": "전체 릴리즈",
        "home": "홈",
        "docs_heading": "문서",
        "toc_heading": "이 페이지의 목차",
        "lang_name": "한국어",
        "lang_label": "언어 · 한국어",
        "og_locale": "ko_KR",
        "og_image": "assets/sample-ko.jpg",
        "og_alt": "파란색과 흰색 블록으로 된 고리와 주황색 공이 있는 OverPoint 표지",
        "not_found_title": "페이지를 찾을 수 없습니다",
        "not_found_lead": "요청하신 페이지의 주소가 바뀌었거나 존재하지 않습니다.",
        "menu": "메뉴",
        "contact": "문의",
        "enlarge": "스크린샷 확대",
        "close": "닫기",
        "copy": "복사",
        "copied": "복사됨",
        "section_link": "이 섹션 링크",
        "previous": "이전",
        "next": "다음",
        "latest": "최신",
        "read_notes": "릴리즈 노트 보기",
        "download_dmg": "DMG 다운로드",
        "checksum": "SHA-256",
        "releases_title": "릴리즈 노트",
        "releases_lead": "Mac용 OverPoint의 버전별 변경 사항, 설치 파일, SHA-256 체크섬을 확인할 수 있습니다.",
        "guide_desc": "주제나 파워포인트·PDF로 AI 슬라이드 자동 제작, HTML 프레젠테이션 편집과 발표를 안내하는 OverPoint 사용 설명서입니다.",
        "format_desc": "OverPoint의 편집 가능하고 상호작용하는 HTML 프레젠테이션 및 AI 슬라이드 규격인 OPHTML 1.0 문서입니다.",
        "releases_desc": "OverPoint 버전별 릴리즈 노트, 설치 파일 다운로드, SHA-256 체크섬 안내입니다.",
        "keywords": "OverPoint, AI 프레젠테이션, AI 슬라이드, 슬라이드 자동 제작, PPT 자동 제작, 파워포인트, 파워포인트 AI, 프레젠테이션 제작, HTML 슬라이드, HTML 프레젠테이션, 슬라이드, AI",
        "screenshot_dialog": "OverPoint 스크린샷",
        "mac_req": "Apple silicon · macOS 13 이상",
        "privacy": "개인정보 안내",
        "privacy_desc": "발표 자료는 Mac에만 머무르며, 웹사이트와 앱이 수집하는 최소한의 익명 이용 통계를 안내합니다.",
        "license": "라이선스",
        "license_desc": "Mac용 OverPoint 앱 사용권, OPHTML 규격(CC BY 4.0), 시작용·예제 슬라이드 코드(MIT-0) 라이선스 안내입니다.",
    },
    "ja": {
        "skip": "本文へ移動",
        "nav_label": "メインメニュー",
        "features": "AIとつくる",
        "guide": "ユーザーガイド",
        "ophtml": "OPHTML仕様",
        "ophtml_short": "OPHTML仕様",
        "releases": "リリースノート",
        "all_releases": "すべてのリリース",
        "home": "ホーム",
        "docs_heading": "ドキュメント",
        "toc_heading": "このページの目次",
        "lang_name": "日本語",
        "lang_label": "言語 · 日本語",
        "og_locale": "ja_JP",
        "og_image": "assets/sample-ja.jpg",
        "og_alt": "青と白のブロックでできたリングとオレンジのボールが描かれたOverPointの表紙",
        "not_found_title": "ページが見つかりません",
        "not_found_lead": "お探しのページは移動したか、存在しない可能性があります。",
        "menu": "メニュー",
        "contact": "お問い合わせ",
        "enlarge": "スクリーンショットを拡大",
        "close": "閉じる",
        "copy": "コピー",
        "copied": "コピー済み",
        "section_link": "このセクションへのリンク",
        "previous": "前へ",
        "next": "次へ",
        "latest": "最新",
        "read_notes": "リリースノートを読む",
        "download_dmg": "DMGをダウンロード",
        "checksum": "SHA-256",
        "releases_title": "リリースノート",
        "releases_lead": "Mac版OverPointの更新内容、インストーラ、SHA-256チェックサムを確認できます。",
        "guide_desc": "テーマやパワーポイント（PPTX）・PDFからのAIスライド自動作成、HTMLスライドの編集、発表方法を解説するOverPointユーザーガイドです。",
        "format_desc": "編集とインタラクションに対応したOverPointのHTMLプレゼンテーション・AIスライド形式「OPHTML 1.0」仕様書です。",
        "releases_desc": "OverPointのリリースノート、インストーラのダウンロード、SHA-256チェックサムです。",
        "keywords": "OverPoint, AIプレゼン, AIプレゼンテーション, AIスライド, AIスライド作成, スライド自動作成, パワーポイント, PowerPoint, パワポ自動作成, HTMLスライド, HTMLプレゼンテーション, スライド, プレゼンテーション, AI",
        "screenshot_dialog": "OverPointのスクリーンショット",
        "mac_req": "Apple silicon · macOS 13以降",
        "privacy": "プライバシー",
        "privacy_desc": "OverPointにおけるプレゼンテーションデータのローカル処理と、WebサイトおよびMacアプリの最小限の匿名統計に関する案内です。",
        "license": "ライセンス",
        "license_desc": "Mac版OverPointの利用許諾、OPHTML仕様（CC BY 4.0）、スターターおよびサンプルコード（MIT-0）のライセンス案内です。",
    },
    "zh-Hans": {
        "skip": "跳至正文",
        "nav_label": "主导航",
        "features": "与 AI 共创",
        "guide": "使用指南",
        "ophtml": "OPHTML 规范",
        "ophtml_short": "OPHTML 规范",
        "releases": "发行说明",
        "all_releases": "全部版本",
        "home": "首页",
        "docs_heading": "文档",
        "toc_heading": "本页目录",
        "lang_name": "简体中文",
        "lang_label": "语言 · 简体中文",
        "og_locale": "zh_CN",
        "og_image": "assets/sample-zh-Hans.jpg",
        "og_alt": "带有蓝白方块圆环和橙色小球的 OverPoint 封面",
        "not_found_title": "找不到页面",
        "not_found_lead": "你访问的页面可能已移动或不存在。",
        "menu": "菜单",
        "contact": "联系",
        "enlarge": "放大截图",
        "close": "关闭",
        "copy": "复制",
        "copied": "已复制",
        "section_link": "本节链接",
        "previous": "上一页",
        "next": "下一页",
        "latest": "最新",
        "read_notes": "查看发行说明",
        "download_dmg": "下载 DMG",
        "checksum": "SHA-256",
        "releases_title": "发行说明",
        "releases_lead": "查看 Mac 版 OverPoint 的版本更新、安装包和 SHA-256 校验和。",
        "guide_desc": "OverPoint 使用指南：从主题、PowerPoint (PPTX) 或 PDF 自动制作幻灯片，编辑交互式 HTML 幻灯片并进行 AI 演示文稿放映。",
        "format_desc": "支持直接编辑与交互的 OverPoint HTML 演示文稿与 AI 幻灯片格式 OPHTML 1.0 规范。",
        "releases_desc": "OverPoint 版本发行说明、安装包下载与 SHA-256 校验和。",
        "keywords": "OverPoint, AI 演示文稿, AI 幻灯片, AI PPT, 自动制作幻灯片, 自动生成幻灯片, PowerPoint, PPT 自动生成, HTML 幻灯片, HTML 演示文稿, 幻灯片, 演示文稿, AI",
        "screenshot_dialog": "OverPoint 截图",
        "mac_req": "Apple silicon · macOS 13 或更高版本",
        "privacy": "隐私说明",
        "privacy_desc": "了解 OverPoint 如何在本地处理演示文稿文件，以及网站和 Mac 应用仅收集的最少匿名统计信息。",
        "license": "许可协议",
        "license_desc": "Mac 版 OverPoint 软件使用许可、OPHTML 规范（CC BY 4.0）以及入门与示例代码（MIT-0）许可说明。",
    },
    "fr": {
        "skip": "Aller au contenu",
        "nav_label": "Navigation principale",
        "features": "Créer avec l’IA",
        "guide": "Guide",
        "ophtml": "Format OPHTML",
        "ophtml_short": "Format OPHTML",
        "releases": "Notes de version",
        "all_releases": "Toutes les versions",
        "home": "Accueil",
        "docs_heading": "Documentation",
        "toc_heading": "Sur cette page",
        "lang_name": "Français",
        "lang_label": "Langue · Français",
        "og_locale": "fr_FR",
        "og_image": "assets/sample-fr.jpg",
        "og_alt": "Couverture d’OverPoint avec un anneau de blocs bleus et blancs et une boule orange",
        "not_found_title": "Page introuvable",
        "not_found_lead": "La page que vous cherchez a peut-être été déplacée ou n’existe pas.",
        "menu": "Menu",
        "contact": "Contact",
        "enlarge": "Agrandir la capture",
        "close": "Fermer",
        "copy": "Copier",
        "copied": "Copié",
        "section_link": "Lien vers la section",
        "previous": "Précédent",
        "next": "Suivant",
        "latest": "Dernière",
        "read_notes": "Lire les notes de version",
        "download_dmg": "Télécharger le DMG",
        "checksum": "SHA-256",
        "releases_title": "Notes de version",
        "releases_lead": "Mises à jour, programmes d’installation et sommes de contrôle SHA-256 d’OverPoint pour Mac.",
        "guide_desc": "Guide OverPoint : création automatique de diapositives IA à partir d’un sujet, d’un fichier PowerPoint ou PDF, édition de présentations HTML et présentation.",
        "format_desc": "Spécification OPHTML 1.0 du format de présentations HTML et de diapositives IA interactives et modifiables d’OverPoint.",
        "releases_desc": "Notes de version, téléchargements et sommes de contrôle SHA-256 d’OverPoint.",
        "keywords": "OverPoint, présentation IA, générateur de présentation IA, diapositives IA, slides IA, création automatique de diapositives, PowerPoint, PowerPoint IA, diapositives HTML, présentation HTML, diapositives, présentations, IA",
        "screenshot_dialog": "Capture d’écran d’OverPoint",
        "mac_req": "Apple silicon · macOS 13 ou ultérieur",
        "privacy": "Confidentialité",
        "privacy_desc": "Découvrez comment OverPoint traite vos présentations localement et quelles statistiques anonymes minimales le site et l’application Mac recueillent.",
        "license": "Licence",
        "license_desc": "Conditions de licence d’OverPoint pour Mac, de la spécification OPHTML (CC BY 4.0) et des modèles de départ (MIT-0).",
    },
    "de": {
        "skip": "Zum Inhalt",
        "nav_label": "Hauptnavigation",
        "features": "Mit KI gestalten",
        "guide": "Anleitung",
        "ophtml": "OPHTML-Format",
        "ophtml_short": "OPHTML-Format",
        "releases": "Versionshinweise",
        "all_releases": "Alle Versionen",
        "home": "Startseite",
        "docs_heading": "Dokumentation",
        "toc_heading": "Auf dieser Seite",
        "lang_name": "Deutsch",
        "lang_label": "Sprache · Deutsch",
        "og_locale": "de_DE",
        "og_image": "assets/sample-de.jpg",
        "og_alt": "Das OverPoint-Titelbild mit einem Ring aus blauen und weißen Blöcken und einer orangen Kugel",
        "not_found_title": "Seite nicht gefunden",
        "not_found_lead": "Die gesuchte Seite wurde möglicherweise verschoben oder existiert nicht.",
        "menu": "Menü",
        "contact": "Kontakt",
        "enlarge": "Bildschirmfoto vergrößern",
        "close": "Schließen",
        "copy": "Kopieren",
        "copied": "Kopiert",
        "section_link": "Link zum Abschnitt",
        "previous": "Zurück",
        "next": "Weiter",
        "latest": "Aktuell",
        "read_notes": "Versionshinweise lesen",
        "download_dmg": "DMG laden",
        "checksum": "SHA-256",
        "releases_title": "Versionshinweise",
        "releases_lead": "Updates, Installationsdateien und SHA-256-Prüfsummen für OverPoint für Mac.",
        "guide_desc": "OverPoint-Anleitung: Automatische Folienerstellung mit KI aus Themen, PowerPoint- oder PDF-Dateien sowie Bearbeitung und Vortrag von HTML-Präsentationen.",
        "format_desc": "OPHTML-1.0-Spezifikation für bearbeitbare, interaktive HTML-Präsentationen und KI-Folien in OverPoint.",
        "releases_desc": "Versionshinweise, Installationsdateien und SHA-256-Prüfsummen für OverPoint.",
        "keywords": "OverPoint, KI-Präsentation, KI-Präsentation erstellen, KI-Folien, automatische Folienerstellung, PowerPoint, PowerPoint KI, HTML-Folien, HTML-Präsentation, Folien, Präsentationen, KI",
        "screenshot_dialog": "Bildschirmfoto von OverPoint",
        "mac_req": "Apple silicon · macOS 13 oder neuer",
        "privacy": "Datenschutz",
        "privacy_desc": "Erfahre, wie OverPoint deine Präsentationen lokal auf dem Mac verarbeitet und welche minimalen anonymen Nutzungsstatistiken Website und App erheben.",
        "license": "Lizenz",
        "license_desc": "Lizenzbedingungen für OverPoint für Mac, die OPHTML-Spezifikation (CC BY 4.0) und die Startvorlagen (MIT-0).",
    },
}


def version_key(version):
    return tuple(int(part) for part in version.split("."))


def discover_releases():
    versions = []
    rel_dir = ROOT / "releases"
    if not rel_dir.exists():
        return versions
    for path in rel_dir.iterdir():
        m = re.fullmatch(r"(\d+\.\d+\.\d+)\.md", path.name)
        if m:
            versions.append(m.group(1))
    versions.sort(key=version_key, reverse=True)
    return versions


def rel_url(from_dir, target, frag=""):
    """Relative URL from site directory `from_dir` ('' for root) to `target`."""
    is_dir = target == "" or target.endswith("/")
    clean_from = from_dir.strip("/")
    clean_target = target.strip("/")
    if clean_from == clean_target:
        url = "./" if is_dir else posixpath.basename(clean_target)
    else:
        rel = posixpath.relpath(clean_target or ".", clean_from or ".")
        if rel == ".":
            url = "./"
        elif is_dir:
            url = rel.rstrip("/") + "/"
        else:
            url = rel
    if frag:
        url += "#" + frag
    return url


def map_repo_path(repo_rel, lang):
    """Maps a source-repository relative path (e.g. docs/guide.md) to a site target."""
    norm = posixpath.normpath(repo_rel).lstrip("/")
    prefix = lang_prefix(lang)
    if norm == ".":
        return prefix
    if norm == "docs/guide.md":
        return "guide/"
    m = re.fullmatch(r"docs/guide\.([A-Za-z-]+)\.md", norm)
    if m and m.group(1) in LANGUAGES:
        return f"{lang_prefix(m.group(1))}guide/"
    if norm in ("docs/ophtml.md", "docs/html-format.md"):
        return "ophtml/"
    m = re.fullmatch(r"docs/(?:ophtml|html-format)\.([A-Za-z-]+)\.md", norm)
    if m and m.group(1) in LANGUAGES:
        return f"{lang_prefix(m.group(1))}ophtml/"
    if norm == "docs/privacy.md":
        return "privacy/"
    m = re.fullmatch(r"docs/privacy\.([A-Za-z-]+)\.md", norm)
    if m and m.group(1) in LANGUAGES:
        return f"{lang_prefix(m.group(1))}privacy/"
    if norm == "docs/license.md":
        return "license/"
    m = re.fullmatch(r"docs/license\.([A-Za-z-]+)\.md", norm)
    if m and m.group(1) in LANGUAGES:
        return f"{lang_prefix(m.group(1))}license/"
    if norm in ("releases", "releases/"):
        return f"{prefix}releases/"
    m = re.fullmatch(r"releases/(\d+\.\d+\.\d+)\.md", norm)
    if m:
        return f"releases/{m.group(1)}/"
    m = re.fullmatch(r"releases/(\d+\.\d+\.\d+)\.([A-Za-z-]+)\.md", norm)
    if m and m.group(2) in LANGUAGES:
        return f"{lang_prefix(m.group(2))}releases/{m.group(1)}/"
    return norm


def resolve_link(raw_url, source_dir, out_dir, lang):
    """Rewrites a Markdown link/image URL for the static website. Returns (url, is_external)."""
    url = raw_url.strip()
    if not url:
        return url, False
    if url.startswith("#"):
        return url, False

    parsed = urlsplit(url)
    frag = parsed.fragment
    base = url.split("#", 1)[0]

    def site_url(target):
        if lang == "en" and target == "" and not parsed.query:
            root_rel = rel_url(out_dir, "")
            return f"{root_rel}?lang=en#{frag}" if frag else f"{root_rel}?lang=en"
        return rel_url(out_dir, target, frag)

    # Legacy GitHub blob/tree links into the website repository.
    if base.startswith(GH_BLOB_PREFIX):
        repo_rel = base[len(GH_BLOB_PREFIX):]
        target = map_repo_path(repo_rel, lang)
        return site_url(target), False
    if base.startswith(GH_TREE_PREFIX):
        repo_rel = base[len(GH_TREE_PREFIX):]
        target = map_repo_path(repo_rel, lang)
        return site_url(target), False

    # Same-site absolute URLs become relative links so local previews stay local.
    for origin in LEGACY_ORIGINS:
        if base == origin or base.startswith(origin + "/"):
            site_path = base[len(origin):].lstrip("/")
            if site_path.endswith(".md"):
                site_path = map_repo_path(site_path, lang)
            return site_url(site_path), False

    if parsed.scheme == "mailto":
        return url, False
    if parsed.scheme in ("http", "https"):
        return url, True

    # Relative path resolved against the Markdown file's directory in the repo.
    joined = posixpath.normpath(posixpath.join(source_dir, base))
    target = map_repo_path(joined, lang)
    return site_url(target), False


def strip_markdown_inline(text):
    """Plain text form of inline Markdown, used for heading IDs and summaries."""
    out = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    out = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", out)
    out = re.sub(r"`([^`]*)`", r"\1", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"\1", out)
    out = re.sub(r"\*([^*]+)\*", r"\1", out)
    out = re.sub(r"\\([\\`*_{}\[\]()#+\-.!|])", r"\1", out)
    return out.strip()


def slugify(text, seen):
    """GitHub-compatible heading slug (supports Unicode / Hangul)."""
    plain = strip_markdown_inline(text).lower()
    chars = []
    for ch in plain:
        if ch.isalnum() or ch in (" ", "-", "_"):
            chars.append(ch)
    base = "".join(chars).strip().replace(" ", "-")
    if not base:
        base = "section"
    count = seen.get(base, 0)
    seen[base] = count + 1
    return base if count == 0 else f"{base}-{count}"


def image_dimensions(site_rel_path):
    """Reads (width, height) from PNG headers without external libraries."""
    path = ROOT / site_rel_path.lstrip("/")
    if not path.is_file():
        return None
    data = path.read_bytes()[:32]
    if len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        return struct.unpack(">II", data[16:24])
    return None


def find_matching_bracket(text, start):
    """Finds the closing `]` matching `text[start] == '['`, skipping code spans."""
    depth = 0
    i = start
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == "`":
            ticks = 1
            while i + ticks < n and text[i + ticks] == "`":
                ticks += 1
            end = text.find("`" * ticks, i + ticks)
            if end != -1:
                i = end + ticks
                continue
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return -1


def render_inline(text, ctx):
    """Renders inline Markdown (code, bold, italic, links, images, escapes) to HTML."""
    out = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]

        # Backslash escape
        if ch == "\\" and i + 1 < n and text[i + 1] in r"\`*_{}[]()#+-.!|":
            out.append(escape(text[i + 1], quote=False))
            i += 2
            continue

        # Code span
        if ch == "`":
            ticks = 1
            while i + ticks < n and text[i + ticks] == "`":
                ticks += 1
            end = text.find("`" * ticks, i + ticks)
            if end != -1:
                content = text[i + ticks:end]
                if len(content) >= 2 and content[0] == " " and content[-1] == " " and content.strip():
                    content = content[1:-1]
                out.append(f"<code>{escape(content, quote=False)}</code>")
                i = end + ticks
                continue

        # Inline image
        if ch == "!" and i + 1 < n and text[i + 1] == "[":
            close_b = find_matching_bracket(text, i + 1)
            if close_b != -1 and close_b + 1 < n and text[close_b + 1] == "(":
                close_p = text.find(")", close_b + 2)
                if close_p != -1:
                    alt = text[i + 2:close_b]
                    raw_src = text[close_b + 2:close_p]
                    src, _ = resolve_link(raw_src, ctx["source_dir"], ctx["out_dir"], ctx["lang"])
                    out.append(f'<img src="{escape(src, quote=True)}" alt="{escape(alt, quote=True)}">')
                    i = close_p + 1
                    continue

        # Link
        if ch == "[":
            close_b = find_matching_bracket(text, i)
            if close_b != -1 and close_b + 1 < n and text[close_b + 1] == "(":
                # Find matching ')' balancing nested parentheses
                p = close_b + 2
                pdepth = 1
                while p < n and pdepth > 0:
                    if text[p] == "(":
                        pdepth += 1
                    elif text[p] == ")":
                        pdepth -= 1
                    p += 1
                if pdepth == 0:
                    label = text[i + 1:close_b]
                    raw_href = text[close_b + 2:p - 1]
                    href, external = resolve_link(raw_href, ctx["source_dir"], ctx["out_dir"], ctx["lang"])
                    attrs = f'href="{escape(href, quote=True)}"'
                    if external:
                        attrs += ' target="_blank" rel="noopener"'
                    out.append(f"<a {attrs}>{render_inline(label, ctx)}</a>")
                    i = p
                    continue

        # Strong **...**
        if text.startswith("**", i):
            end = text.find("**", i + 2)
            if end != -1 and end > i + 2:
                out.append(f"<strong>{render_inline(text[i + 2:end], ctx)}</strong>")
                i = end + 2
                continue

        # Emphasis *...*
        if ch == "*" and i + 1 < n and not text[i + 1].isspace():
            end = text.find("*", i + 1)
            if end != -1 and end > i + 1 and not text[end - 1].isspace():
                out.append(f"<em>{render_inline(text[i + 1:end], ctx)}</em>")
                i = end + 1
                continue

        out.append(escape(ch, quote=False))
        i += 1

    return "".join(out)


def split_table_row(line):
    """Splits a Markdown pipe table row into trimmed cell strings."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith(r"\|"):
        s = s[:-1]
    cells = []
    buf = []
    code_ticks = 0
    i = 0
    while i < len(s):
        ch = s[i]
        if code_ticks == 0 and ch == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            buf.append("|")
            i += 2
            continue
        if ch == "`":
            ticks = 1
            while i + ticks < len(s) and s[i + ticks] == "`":
                ticks += 1
            if code_ticks == 0:
                if s.find("`" * ticks, i + ticks) != -1:
                    code_ticks = ticks
            elif ticks == code_ticks:
                code_ticks = 0
            buf.append("`" * ticks)
            i += ticks
            continue
        if ch == "|" and code_ticks == 0:
            cells.append("".join(buf).strip())
            buf = []
            i += 1
            continue
        buf.append(ch)
        i += 1
    cells.append("".join(buf).strip())
    return cells


def is_table_separator(line):
    cells = split_table_row(line)
    if not cells:
        return False
    return all(re.fullmatch(r":?-{3,}:?", c) for c in cells)


def is_lang_switcher_line(line):
    """Detects the GitHub-only `**English** · [한국어](...)` bar under H1."""
    return "·" in line and "English" in line and "한국어" in line


def render_figure(alt, raw_src, ctx):
    src, _ = resolve_link(raw_src, ctx["source_dir"], ctx["out_dir"], ctx["lang"])
    repo_rel = posixpath.normpath(posixpath.join(ctx["source_dir"], raw_src.strip()))
    dims = image_dimensions(repo_rel)
    dim_attrs = f' width="{dims[0]}" height="{dims[1]}"' if dims else ""
    loading = "eager" if ctx["figure_count"] == 0 else "lazy"
    ctx["figure_count"] += 1
    icons = rel_url(ctx["out_dir"], "assets/icons.svg")
    label = escape(STRINGS[ctx["lang"]]["enlarge"], quote=True)
    return (
        '<figure class="doc-figure">'
        f'<button type="button" class="doc-shot" aria-label="{label}">'
        f'<img src="{escape(src, quote=True)}" alt="{escape(alt, quote=True)}"{dim_attrs} loading="{loading}">'
        f'<span class="zoom-hint" aria-hidden="true"><svg class="icon"><use href="{icons}#expand"></use></svg></span>'
        "</button>"
        "</figure>"
    )


def parse_markdown(md_text, source_dir, out_dir, lang):
    """Parses Markdown into {title, lead, toc, html}."""
    # `<!-- code: ../examples/starter.html -->` stands for the text of that file as a code block.
    md_text = re.sub(
        r"^<!-- code: (\S+\.(\w+)) -->$",
        lambda m: f"```{m[2]}\n{(ROOT / source_dir / m[1]).read_text(encoding='utf-8')}```",
        md_text,
        flags=re.M,
    )
    lines = md_text.replace("\r\n", "\n").split("\n")
    ctx = {"source_dir": source_dir, "out_dir": out_dir, "lang": lang, "figure_count": 0}
    seen_ids = {}
    toc = []
    blocks = []
    title = ""
    lead_raw = ""
    lead_html = ""
    i = 0
    n = len(lines)
    expecting_intro = True

    def is_block_start(idx):
        if idx >= n:
            return True
        ln = lines[idx]
        s = ln.strip()
        if not s:
            return True
        if s.startswith("```"):
            return True
        if re.match(r"^#{1,6}\s+", s):
            return True
        if s.startswith(">"):
            return True
        if re.match(r"^[-*]\s+", s) or re.match(r"^\d+\.\s+", s):
            return True
        if re.fullmatch(r"!\[[^\]]*\]\([^)]+\)", s):
            return True
        if "|" in s and idx + 1 < n and is_table_separator(lines[idx + 1]):
            return True
        return False

    while i < n:
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue

        # Fenced code block
        fence = re.match(r"^```([A-Za-z0-9_-]*)\s*$", stripped)
        if fence:
            code_lang = fence.group(1).lower()
            i += 1
            code_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            if i < n:
                i += 1
            code_text = "\n".join(code_lines)
            lang_label = CODE_LANG_NAMES.get(code_lang, code_lang.upper() if code_lang else "Code")
            copy_label = escape(STRINGS[lang]["copy"], quote=False)
            done_label = escape(STRINGS[lang]["copied"], quote=True)
            blocks.append(
                '<div class="code-block">'
                '<div class="code-bar">'
                f'<span class="code-lang">{escape(lang_label, quote=False)}</span>'
                f'<button type="button" class="copy-code" data-done="{done_label}">{copy_label}</button>'
                "</div>"
                f"<pre><code>{escape(code_text, quote=False)}</code></pre>"
                "</div>"
            )
            expecting_intro = False
            continue

        # Heading
        hm = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if hm:
            level = len(hm.group(1))
            raw_heading = hm.group(2).strip()
            if level == 1 and not title:
                title = strip_markdown_inline(raw_heading)
                i += 1
                continue
            hid = slugify(raw_heading, seen_ids)
            plain_heading = strip_markdown_inline(raw_heading)
            if level in (2, 3):
                toc.append((level, hid, plain_heading))
            sec_label = escape(f'{STRINGS[lang]["section_link"]}: {plain_heading}', quote=True)
            blocks.append(
                f'<h{level} id="{escape(hid, quote=True)}">'
                f'{render_inline(raw_heading, ctx)}'
                f'<a class="heading-anchor" href="#{escape(hid, quote=True)}" aria-label="{sec_label}">#</a>'
                f"</h{level}>"
            )
            expecting_intro = False
            i += 1
            continue

        # Standalone image paragraph
        im = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", stripped)
        if im:
            blocks.append(render_figure(im.group(1), im.group(2), ctx))
            expecting_intro = False
            i += 1
            continue

        # Pipe table
        if "|" in stripped and i + 1 < n and is_table_separator(lines[i + 1]):
            headers = split_table_row(lines[i])
            i += 2
            rows = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                i += 1
            th_html = "".join(f"<th>{render_inline(cell, ctx)}</th>" for cell in headers)
            tr_html = []
            for row in rows:
                padded = row + [""] * max(0, len(headers) - len(row))
                tds = "".join(f"<td>{render_inline(cell, ctx)}</td>" for cell in padded[:len(headers)])
                tr_html.append(f"<tr>{tds}</tr>")
            blocks.append(
                '<div class="table-wrap"><table>'
                f"<thead><tr>{th_html}</tr></thead>"
                f'<tbody>{"".join(tr_html)}</tbody>'
                "</table></div>"
            )
            expecting_intro = False
            continue

        # Blockquote
        if stripped.startswith(">"):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            q_paras = [p.strip() for p in "\n".join(q_lines).split("\n\n") if p.strip()]
            q_html = "".join(f'<p>{render_inline(" ".join(p.splitlines()), ctx)}</p>' for p in q_paras)
            blocks.append(f"<blockquote>{q_html}</blockquote>")
            expecting_intro = False
            continue

        # Task list or unordered list
        if re.match(r"^[-*]\s+", stripped):
            items = []
            is_task = True
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                item_text = re.sub(r"^[-*]\s+", "", lines[i].strip())
                i += 1
                while i < n and lines[i].startswith("  ") and lines[i].strip():
                    item_text += " " + lines[i].strip()
                    i += 1
                tm = re.match(r"^\[([ xX])\]\s+(.*)$", item_text)
                if tm:
                    items.append((tm.group(1).lower() == "x", tm.group(2)))
                else:
                    is_task = False
                    items.append((None, item_text))
            if is_task:
                li_html = []
                for checked, text in items:
                    chk = " checked" if checked else ""
                    li_html.append(
                        f'<li><label><input type="checkbox"{chk}>'
                        f"<span>{render_inline(text, ctx)}</span></label></li>"
                    )
                blocks.append(f'<ul class="task-list">{"".join(li_html)}</ul>')
            else:
                li_html = "".join(f"<li>{render_inline(text, ctx)}</li>" for _, text in items)
                blocks.append(f"<ul>{li_html}</ul>")
            expecting_intro = False
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                item_text = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                i += 1
                while i < n and lines[i].startswith("  ") and lines[i].strip():
                    item_text += " " + lines[i].strip()
                    i += 1
                items.append(item_text)
            li_html = "".join(f"<li>{render_inline(text, ctx)}</li>" for text in items)
            blocks.append(f"<ol>{li_html}</ol>")
            expecting_intro = False
            continue

        # Paragraph
        p_lines = [stripped]
        i += 1
        while i < n and not is_block_start(i):
            p_lines.append(lines[i].strip())
            i += 1
        para = " ".join(p_lines)

        # Omit the GitHub-only top language switcher (`**English** · [한국어](...)`).
        if expecting_intro and not blocks and not lead_html and is_lang_switcher_line(para):
            continue

        # Promote the first descriptive prose paragraph under H1 to the banner lead.
        if expecting_intro and not lead_html and " · " not in para:
            lead_raw = para
            lead_html = render_inline(para, ctx)
            expecting_intro = False
            continue

        blocks.append(f"<p>{render_inline(para, ctx)}</p>")

    return {
        "title": title,
        "lead_raw": lead_raw,
        "lead": lead_html,
        "toc": toc,
        "html": "\n".join(blocks),
    }


def render_support(lang, out_dir):
    t = {k: escape(v) for k, v in SUPPORT[lang].items()}
    guide = rel_url(out_dir, f"{lang_prefix(lang)}guide/")
    icons = rel_url(out_dir, "assets/icons.svg")
    messages = " ".join(
        f'data-{key}="{t[key]}"'
        for key in ("missing", "progress", "retry", "invalid", "sensitive", "busy")
    )

    return f"""    <div class="support">
      <div class="wrap support-layout">
        <div class="support-intro">
          <h1>{t['title']}</h1>
          <p>{t['intro']}</p>
          <a href="{guide}"><svg aria-hidden="true" class="icon"><use href="{icons}#notes"></use></svg>{escape(STRINGS[lang]['guide'])}</a>
        </div>
        <section class="support-panel" aria-label="{t['link']}">
          <p id="form-fallback">{t['nojs']}</p>
          <form id="feedback" method="post" autocomplete="off" hidden>
            <fieldset>
              <legend>{t['type']}</legend>
              <div class="feedback-kinds">
                <label><input type="radio" name="kind" value="problem" checked><span>{t['problem']}</span></label>
                <label><input type="radio" name="kind" value="idea"><span>{t['idea']}</span></label>
              </div>
            </fieldset>
            <label>{t['subject']}
              <input name="subject" type="text" maxlength="120" required data-problem="{t['problemTitle']}" data-idea="{t['ideaTitle']}">
            </label>
            <label>{t['details']}
              <textarea name="details" rows="5" maxlength="4000" required data-problem="{t['problemHint']}" data-idea="{t['ideaHint']}"></textarea>
            </label>
            <div class="support-versions">
              <label>{t['version']} <small>({t['optional']})</small>
                <input name="version" type="text" maxlength="32" spellcheck="false">
              </label>
              <label>{t['system']} <small>({t['optional']})</small>
                <input name="system" type="text" maxlength="32" spellcheck="false">
              </label>
            </div>
            <input name="website" type="text" tabindex="-1" autocomplete="off" hidden>
            <div class="support-privacy">
              <label><input type="checkbox" name="consent" required aria-describedby="privacy">{t['consent']}</label>
              <p id="privacy">{t['privacy']}</p>
            </div>
            <button class="button primary" type="submit">{t['send']}</button>
            <p class="support-notice" role="status" {messages}></p>
          </form>
          <div id="received" hidden>
            <p tabindex="-1">{t['received']}</p>
            <button type="button" class="button secondary">{t['another']}</button>
          </div>
          <p class="support-email">{t['private']} <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></p>
        </section>
      </div>
    </div>"""


def render_page(
    *,
    lang,
    out_dir,
    page_title,
    h1_title,
    description,
    active_section,
    page_subpath,
    crumbs,
    lead_html,
    banner_actions_html,
    toc,
    article_html,
    pager,
    latest_version,
    include_dialog=False,
):
    s = STRINGS[lang]
    prefix = lang_prefix(lang)
    home_target = prefix
    guide_target = f"{prefix}guide/"
    format_target = f"{prefix}ophtml/"
    releases_index_target = f"{prefix}releases/"
    latest_release_target = f"{prefix}releases/{latest_version}/" if latest_version else releases_index_target

    home_href = rel_url(out_dir, home_target) + ("?lang=en" if lang == "en" else "")
    features_href = rel_url(out_dir, home_target) + ("?lang=en#features" if lang == "en" else "#features")
    support_href = rel_url(out_dir, f"{prefix}support/")
    privacy_href = rel_url(out_dir, f"{prefix}privacy/")
    license_href = rel_url(out_dir, f"{prefix}license/")
    guide_href = rel_url(out_dir, guide_target)
    format_href = rel_url(out_dir, format_target)
    releases_href = rel_url(out_dir, releases_index_target)
    latest_release_href = rel_url(out_dir, latest_release_target)

    alt_hrefs = {lg: rel_url(out_dir, f"{lang_prefix(lg)}{page_subpath}") for lg in LANGUAGES}
    alt_urls = {lg: f"{SITE_ORIGIN}/{lang_prefix(lg)}{page_subpath}" for lg in LANGUAGES}
    hreflang_links = "\n".join(
        f'  <link rel="alternate" hreflang="{lg}" href="{escape(alt_urls[lg], quote=True)}">'
        for lg in LANGUAGES
    ) + f'\n  <link rel="alternate" hreflang="x-default" href="{escape(alt_urls["en"], quote=True)}">'
    cur_attr = ' aria-current="page"'
    lang_menu_items = "\n".join(
        f'          <a href="{escape(alt_hrefs[lg], quote=True)}" hreflang="{lg}" lang="{lg}"'
        f'{cur_attr if lg == lang else ""}>{escape(STRINGS[lg]["lang_name"], quote=False)}</a>'
        for lg in LANGUAGES
    )

    favicon = rel_url(out_dir, "assets/favicon.png")
    apple_icon = rel_url(out_dir, "assets/overpoint.png")
    site_css = rel_url(out_dir, "assets/site.css")
    docs_css = rel_url(out_dir, "assets/docs.css")
    docs_js = rel_url(out_dir, "assets/docs.js")
    icons = rel_url(out_dir, "assets/icons.svg")
    canonical = f"{SITE_ORIGIN}/{out_dir.strip('/')}/" if out_dir.strip("/") else f"{SITE_ORIGIN}/"

    nav_guide_cur = ' aria-current="page"' if active_section == "guide" else ""
    nav_format_cur = ' aria-current="page"' if active_section == "ophtml" else ""
    nav_rel_cur = ' aria-current="page"' if active_section == "releases" else ""

    crumb_parts = []
    for idx, (label, target) in enumerate(crumbs):
        if idx > 0:
            crumb_parts.append('<span class="sep" aria-hidden="true">/</span>')
        if target is None:
            crumb_parts.append(f"<span>{escape(label, quote=False)}</span>")
        else:
            crumb_url = home_href if target == home_target else rel_url(out_dir, target)
            crumb_parts.append(f'<a href="{escape(crumb_url, quote=True)}">{escape(label, quote=False)}</a>')
    crumbs_html = "".join(crumb_parts)

    toc_items_html = "\n".join(
        f'          <li class="level-{level}"><a href="#{escape(hid, quote=True)}">{escape(text, quote=False)}</a></li>'
        for level, hid, text in toc
    )

    desktop_toc_block = ""
    mobile_toc_block = ""
    if toc:
        desktop_toc_block = (
            '\n      <div class="side-group">\n'
            f'        <p class="side-heading">{escape(s["toc_heading"], quote=False)}</p>\n'
            '        <ul class="side-toc">\n'
            f"{toc_items_html}\n"
            "        </ul>\n"
            "      </div>"
        )
        mobile_toc_block = (
            '\n        <div class="doc-toc-mobile">\n'
            "          <details>\n"
            f'            <summary>{escape(s["toc_heading"], quote=False)}<svg aria-hidden="true" class="icon"><use href="{icons}#plus"></use></svg></summary>\n'
            "            <ul>\n"
            f"{toc_items_html}\n"
            "            </ul>\n"
            "          </details>\n"
            "        </div>"
        )

    pager_html = ""
    if pager:
        prev_item, next_item = pager
        parts = []
        if prev_item:
            plabel, ptarget = prev_item
            parts.append(
                f'          <a class="pager-prev" href="{escape(rel_url(out_dir, ptarget), quote=True)}">'
                f'<span class="pager-label">{escape(s["previous"], quote=False)}</span>'
                f'<span class="pager-title">← {escape(plabel, quote=False)}</span></a>'
            )
        if next_item:
            nlabel, ntarget = next_item
            parts.append(
                f'          <a class="pager-next" href="{escape(rel_url(out_dir, ntarget), quote=True)}">'
                f'<span class="pager-label">{escape(s["next"], quote=False)}</span>'
                f'<span class="pager-title">{escape(nlabel, quote=False)} →</span></a>'
            )
        pager_html = '\n        <div class="doc-pager" role="navigation" aria-label="Document navigation">\n' + "\n".join(parts) + "\n        </div>"

    lead_block = f'\n        <p class="doc-lead">{lead_html}</p>' if lead_html else ""
    actions_block = f'\n        <div class="doc-banner-actions">{banner_actions_html}</div>' if banner_actions_html else ""
    dialog_block = ""
    if include_dialog:
        dialog_block = (
            f'\n  <dialog aria-label="{escape(s["screenshot_dialog"], quote=True)}">\n'
            f'    <form method="dialog"><button type="submit" aria-label="{escape(s["close"], quote=True)}"><svg aria-hidden="true" class="icon"><use href="{icons}#close"></use></svg></button></form>\n'
            "    <div></div>\n"
            "  </dialog>"
        )

    support_assets = ""
    if active_section == "support":
        support_assets = (
            f'\n  <link rel="stylesheet" href="{rel_url(out_dir, "assets/support.css")}">'
            f'\n  <script src="{rel_url(out_dir, "assets/support.js")}" defer></script>'
        )
        main_content = article_html
    else:
        main_content = f"""    <section class="doc-banner">
      <div class="wrap">
        <div class="doc-crumbs">{crumbs_html}</div>
        <h1>{escape(h1_title, quote=False)}</h1>{lead_block}{actions_block}
      </div>
    </section>

    <div class="doc-shell wrap">
      <aside class="doc-sidebar" aria-label="{escape(s["docs_heading"], quote=True)}">
        <div class="side-group">
          <p class="side-heading">{escape(s["docs_heading"], quote=False)}</p>
          <ul class="side-nav">
            <li><a href="{escape(guide_href, quote=True)}"{nav_guide_cur}>{escape(s["guide"], quote=False)}</a></li>
            <li><a href="{escape(format_href, quote=True)}"{nav_format_cur}>{escape(s["ophtml"], quote=False)}</a></li>
            <li><a href="{escape(releases_href, quote=True)}"{nav_rel_cur}>{escape(s["releases"], quote=False)}</a></li>
          </ul>
        </div>{desktop_toc_block}
      </aside>

      <article class="doc-article">
        <div class="doc-mobile-bar">
          <div class="doc-pills">
            <a href="{escape(guide_href, quote=True)}"{nav_guide_cur}>{escape(s["guide"], quote=False)}</a>
            <a href="{escape(format_href, quote=True)}"{nav_format_cur}>{escape(s["ophtml_short"], quote=False)}</a>
            <a href="{escape(releases_href, quote=True)}"{nav_rel_cur}>{escape(s["releases"], quote=False)}</a>
          </div>{mobile_toc_block}
        </div>
        <div class="doc-prose">
{article_html}
        </div>{pager_html}
      </article>
    </div>"""

    og_type = "website" if active_section in ("support", "privacy", "license") or page_subpath == "releases/" else "article"
    breadcrumb_items = []
    for pos, (label, target) in enumerate(crumbs, 1):
        if target is None:
            item_url = canonical
        else:
            clean_t = target.strip("/")
            item_url = f"{SITE_ORIGIN}/{clean_t}/" if clean_t else f"{SITE_ORIGIN}/"
        breadcrumb_items.append({
            "@type": "ListItem",
            "position": pos,
            "name": label,
            "item": item_url,
        })
    ld_graph = [{
        "@type": "BreadcrumbList",
        "itemListElement": breadcrumb_items,
    }]
    if og_type == "article":
        ld_graph.append({
            "@type": "TechArticle",
            "headline": h1_title,
            "description": description,
            "url": canonical,
            "inLanguage": lang,
            "image": f"{SITE_ORIGIN}/{s['og_image']}",
            "author": {
                "@type": "Organization",
                "name": "OverPoint",
                "url": f"{SITE_ORIGIN}/",
            },
            "publisher": {
                "@type": "Organization",
                "name": "OverPoint",
                "url": f"{SITE_ORIGIN}/",
                "logo": {
                    "@type": "ImageObject",
                    "url": f"{SITE_ORIGIN}/assets/overpoint.png",
                },
            },
        })
    json_ld = json.dumps(
        {"@context": "https://schema.org", "@graph": ld_graph},
        ensure_ascii=False,
        separators=(",", ":"),
    ).replace("</", "<\\/")

    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
{GOOGLE_TAG_HTML}
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(page_title, quote=False)}</title>
  <meta name="description" content="{escape(description, quote=True)}">
  <meta name="keywords" content="{escape(s["keywords"], quote=True)}">
  <meta name="theme-color" content="#ffffff">
  <link rel="canonical" href="{escape(canonical, quote=True)}">
  <meta property="og:site_name" content="OverPoint">
  <meta property="og:locale" content="{s["og_locale"]}">
  <meta property="og:title" content="{escape(page_title, quote=True)}">
  <meta property="og:description" content="{escape(description, quote=True)}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:url" content="{escape(canonical, quote=True)}">
  <meta property="og:image" content="{SITE_ORIGIN}/{s["og_image"]}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="675">
  <meta property="og:image:alt" content="{escape(s["og_alt"], quote=True)}">
  <meta name="twitter:card" content="summary_large_image">
{hreflang_links}
  <script type="application/ld+json">{json_ld}</script>
  <link rel="icon" href="{escape(favicon, quote=True)}">
  <link rel="apple-touch-icon" href="{escape(apple_icon, quote=True)}">
  <link rel="stylesheet" href="{escape(site_css, quote=True)}">
  <link rel="stylesheet" href="{escape(docs_css, quote=True)}">
  <script src="{escape(docs_js, quote=True)}" defer></script>{support_assets}
</head>
<body class="doc-page">
  <a class="skip" href="#main">{escape(s["skip"], quote=False)}</a>
  <div class="topbar-bar">
    <header class="topbar wrap" id="top">
      <a href="{escape(home_href, quote=True)}" class="wordmark"><img src="{escape(apple_icon, quote=True)}" width="48" height="48" alt="">OverPoint</a>
      <nav id="nav" aria-label="{escape(s["nav_label"], quote=True)}">
        <a href="{escape(features_href, quote=True)}">{escape(s["features"], quote=False)}</a>
        <a href="{escape(guide_href, quote=True)}"{nav_guide_cur}>{escape(s["guide"], quote=False)}</a>
        <a href="{escape(latest_release_href, quote=True)}"{nav_rel_cur}>{escape(s["releases"], quote=False)}</a>
      </nav>
      <details class="language">
        <summary aria-label="{escape(s["lang_label"], quote=True)}"><svg aria-hidden="true" class="icon"><use href="{icons}#globe"></use></svg>{escape(s["lang_name"], quote=False)}</summary>
        <div>
{lang_menu_items}
        </div>
      </details>
      <button class="hamburger" type="button" aria-label="{escape(s["menu"], quote=True)}" aria-expanded="false" aria-controls="nav"><svg aria-hidden="true" class="icon"><use href="{icons}#menu"></use></svg><svg aria-hidden="true" class="icon"><use href="{icons}#close"></use></svg></button>
    </header>
  </div>

  <main id="main">
{main_content}
  </main>

  <div class="doc-footer-bar">
    <footer class="wrap">
      <a class="wordmark" href="{escape(home_href, quote=True)}"><img src="{escape(apple_icon, quote=True)}" alt="" width="34" height="34">OverPoint</a>
      <a href="{escape(guide_href, quote=True)}">{escape(s["guide"], quote=False)}</a>
      <a href="{escape(releases_href, quote=True)}">{escape(s["releases"], quote=False)}</a>
      <a href="{support_href}">{escape(SUPPORT[lang]["link"])}</a>
      <a href="{privacy_href}">{escape(s["privacy"], quote=False)}</a>
      <a href="{license_href}">{escape(s["license"], quote=False)}</a>
      <a class="contact" href="mailto:{CONTACT_EMAIL}"><svg aria-hidden="true" class="icon"><use href="{icons}#mail"></use></svg><span>{escape(s["contact"], quote=False)}</span>{CONTACT_EMAIL}</a>
    </footer>
  </div>{dialog_block}
</body>
</html>
"""


def render_redirect(lang, target_rel, canonical_url, title, fragment_map):
    """Generates a lightweight HTML redirect page that preserves and remaps URL fragments."""
    label = "OPHTML 규격으로 이동" if lang == "ko" else "Continue to the OPHTML format"
    mapping_json = json.dumps(fragment_map, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <title>{escape(title, quote=False)}</title>
  <meta name="robots" content="noindex">
  <link rel="canonical" href="{escape(canonical_url, quote=True)}">
  <noscript><meta http-equiv="refresh" content="0; url={escape(target_rel, quote=True)}"></noscript>
  <script>
    (() => {{
      const map = {mapping_json};
      let raw = location.hash.slice(1);
      try {{ raw = decodeURIComponent(raw); }} catch {{}}
      const mapped = map[raw];
      const next = mapped ? "#" + encodeURIComponent(mapped) : location.hash;
      location.replace({json.dumps(target_rel)} + next);
    }})();
  </script>
</head>
<body>
  <p><a href="{escape(target_rel, quote=True)}">{escape(label, quote=False)}</a></p>
</body>
</html>
"""


def render_sitemap(versions):
    """Generates an XML sitemap with xhtml:link hreflang clusters for all canonical pages."""
    subpaths = [
        "",
        "guide/",
        "ophtml/",
        "releases/",
        *[f"releases/{ver}/" for ver in versions],
        "support/",
        "privacy/",
        "license/",
    ]
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for sub in subpaths:
        cluster = {lg: f"{SITE_ORIGIN}/{lang_prefix(lg)}{sub}" for lg in LANGUAGES}
        alt_lines = [
            f'    <xhtml:link rel="alternate" hreflang="{lg}" href="{escape(cluster[lg], quote=True)}" />'
            for lg in LANGUAGES
        ]
        alt_lines.append(
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{escape(cluster["en"], quote=True)}" />'
        )
        for lg in LANGUAGES:
            lines.append("  <url>")
            lines.append(f'    <loc>{escape(cluster[lg], quote=False)}</loc>')
            lines.extend(alt_lines)
            lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def render_404(latest_version):
    """Generates a root-relative custom 404 page (noindex) with client-side localization."""
    s = STRINGS["en"]
    latest_rel = f"releases/{latest_version}/" if latest_version else "releases/"
    i18n = {
        lg: {
            "title": f'{STRINGS[lg]["not_found_title"]} — OverPoint',
            "heading": STRINGS[lg]["not_found_title"],
            "lead": STRINGS[lg]["not_found_lead"],
            "home": STRINGS[lg]["home"],
            "guide": STRINGS[lg]["guide"],
            "ophtml": STRINGS[lg]["ophtml"],
            "privacy": STRINGS[lg]["privacy"],
            "license": STRINGS[lg]["license"],
            "homeHref": "/?lang=en" if lg == "en" else f"/{lg}/",
            "guideHref": f"/{lang_prefix(lg)}guide/",
            "ophtmlHref": f"/{lang_prefix(lg)}ophtml/",
            "privacyHref": f"/{lang_prefix(lg)}privacy/",
            "licenseHref": f"/{lang_prefix(lg)}license/",
        }
        for lg in LANGUAGES
    }
    i18n_json = json.dumps(i18n, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    cur_attr = ' aria-current="page"'
    lang_menu_items = "\n".join(
        f'          <a href="{"/?lang=en" if lg == "en" else f"/{lg}/"}" hreflang="{lg}" lang="{lg}"'
        f'{cur_attr if lg == "en" else ""}>{escape(STRINGS[lg]["lang_name"], quote=False)}</a>'
        for lg in LANGUAGES
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
{GOOGLE_TAG_HTML}
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(s["not_found_title"], quote=False)} — OverPoint</title>
  <meta name="robots" content="noindex">
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" href="/assets/favicon.png">
  <link rel="apple-touch-icon" href="/assets/overpoint.png">
  <link rel="stylesheet" href="/assets/site.css">
  <link rel="stylesheet" href="/assets/docs.css">
  <script src="/assets/docs.js" defer></script>
</head>
<body class="doc-page">
  <a class="skip" href="#main">{escape(s["skip"], quote=False)}</a>
  <div class="topbar-bar">
    <header class="topbar wrap" id="top">
      <a href="/?lang=en" class="wordmark" data-404-home-link><img src="/assets/overpoint.png" width="48" height="48" alt="">OverPoint</a>
      <nav id="nav" aria-label="{escape(s["nav_label"], quote=True)}">
        <a href="/?lang=en#features">{escape(s["features"], quote=False)}</a>
        <a href="/guide/" data-404-guide-link>{escape(s["guide"], quote=False)}</a>
        <a href="/{latest_rel}">{escape(s["releases"], quote=False)}</a>
      </nav>
      <details class="language">
        <summary aria-label="{escape(s["lang_label"], quote=True)}"><svg aria-hidden="true" class="icon"><use href="/assets/icons.svg#globe"></use></svg>{escape(s["lang_name"], quote=False)}</summary>
        <div>
{lang_menu_items}
        </div>
      </details>
      <button class="hamburger" type="button" aria-label="{escape(s["menu"], quote=True)}" aria-expanded="false" aria-controls="nav"><svg aria-hidden="true" class="icon"><use href="/assets/icons.svg#menu"></use></svg><svg aria-hidden="true" class="icon"><use href="/assets/icons.svg#close"></use></svg></button>
    </header>
  </div>

  <main id="main">
    <section class="doc-banner">
      <div class="wrap">
        <div class="doc-crumbs"><a href="/?lang=en" data-404-home-crumb>{escape(s["home"], quote=False)}</a><span class="sep" aria-hidden="true">/</span><span>404</span></div>
        <h1 id="not-found-heading">{escape(s["not_found_title"], quote=False)}</h1>
        <p class="doc-lead" id="not-found-lead">{escape(s["not_found_lead"], quote=False)}</p>
        <div class="doc-banner-actions">
          <a class="button primary" href="/?lang=en" id="not-found-home">{escape(s["home"], quote=False)}</a>
          <a class="button secondary" href="/guide/" id="not-found-guide">{escape(s["guide"], quote=False)}</a>
          <a class="button secondary" href="/ophtml/" id="not-found-ophtml">{escape(s["ophtml"], quote=False)}</a>
        </div>
      </div>
    </section>
  </main>

  <div class="doc-footer-bar">
    <footer class="wrap">
      <a class="wordmark" href="/?lang=en" data-404-home-footer><img src="/assets/overpoint.png" alt="" width="34" height="34">OverPoint</a>
      <a href="/guide/" data-404-guide-footer>{escape(s["guide"], quote=False)}</a>
      <a href="/releases/">{escape(s["releases"], quote=False)}</a>
      <a href="/support/">{escape(SUPPORT["en"]["link"])}</a>
      <a href="/privacy/" data-404-privacy-footer>{escape(s["privacy"], quote=False)}</a>
      <a href="/license/" data-404-license-footer>{escape(s["license"], quote=False)}</a>
      <a class="contact" href="mailto:{CONTACT_EMAIL}"><svg aria-hidden="true" class="icon"><use href="/assets/icons.svg#mail"></use></svg><span>{escape(s["contact"], quote=False)}</span>{CONTACT_EMAIL}</a>
    </footer>
  </div>
  <script>
    (() => {{
      const copy = {i18n_json};
      const seg = location.pathname.split("/").filter(Boolean)[0];
      let lang = copy[seg] ? seg : "";
      if (!lang) {{
        const locales = navigator.languages?.length ? navigator.languages : [navigator.language || "en"];
        for (const tag of locales) {{
          try {{
            const loc = new Intl.Locale(tag);
            const code = loc.language === "zh" ? `zh-${{loc.maximize().script}}` : loc.language;
            if (copy[code]) {{ lang = code; break; }}
          }} catch {{}}
        }}
      }}
      const t = copy[lang];
      if (!t || lang === "en") return;
      document.documentElement.lang = lang;
      document.title = t.title;
      document.getElementById("not-found-heading").textContent = t.heading;
      document.getElementById("not-found-lead").textContent = t.lead;
      const homeBtn = document.getElementById("not-found-home");
      homeBtn.textContent = t.home;
      homeBtn.href = t.homeHref;
      const guideBtn = document.getElementById("not-found-guide");
      guideBtn.textContent = t.guide;
      guideBtn.href = t.guideHref;
      const ophtmlBtn = document.getElementById("not-found-ophtml");
      ophtmlBtn.textContent = t.ophtml;
      ophtmlBtn.href = t.ophtmlHref;
      for (const el of document.querySelectorAll("[data-404-home-link],[data-404-home-footer]")) el.href = t.homeHref;
      const crumb = document.querySelector("[data-404-home-crumb]");
      crumb.textContent = t.home;
      crumb.href = t.homeHref;
      for (const el of document.querySelectorAll("[data-404-guide-link],[data-404-guide-footer]")) {{
        el.textContent = t.guide;
        el.href = t.guideHref;
      }}
      const privFooter = document.querySelector("[data-404-privacy-footer]");
      if (privFooter) {{
        privFooter.textContent = t.privacy;
        privFooter.href = t.privacyHref;
      }}
      const licFooter = document.querySelector("[data-404-license-footer]");
      if (licFooter) {{
        licFooter.textContent = t.license;
        licFooter.href = t.licenseHref;
      }}
    }})();
  </script>
</body>
</html>
"""


def build_all():
    """Returns dict mapping relative output Path -> rendered HTML content."""
    versions = discover_releases()
    latest = versions[0] if versions else None
    outputs = {}

    for lang in LANGUAGES:
        s = STRINGS[lang]
        prefix = lang_prefix(lang)
        suffix = lang_suffix(lang)

        support_dir = f"{prefix}support"
        copy = SUPPORT[lang]
        outputs[pathlib.Path(support_dir) / "index.html"] = render_page(
            lang=lang,
            out_dir=support_dir,
            page_title=f'{copy["title"]} — OverPoint',
            h1_title=copy["title"],
            description=copy["intro"],
            active_section="support",
            page_subpath="support/",
            crumbs=[(s["home"], prefix), (copy["title"], None)],
            lead_html="",
            banner_actions_html="",
            toc=[],
            article_html=render_support(lang, support_dir),
            pager=None,
            latest_version=latest,
        )

        privacy_src = ROOT / "docs" / f"privacy{suffix}"
        privacy_dir = f"{prefix}privacy"
        parsed_priv = parse_markdown(privacy_src.read_text(encoding="utf-8"), "docs", privacy_dir, lang)
        outputs[pathlib.Path(privacy_dir) / "index.html"] = render_page(
            lang=lang,
            out_dir=privacy_dir,
            page_title=f'{parsed_priv["title"]} — OverPoint',
            h1_title=parsed_priv["title"],
            description=s["privacy_desc"],
            active_section="privacy",
            page_subpath="privacy/",
            crumbs=[(s["home"], prefix), (s["privacy"], None)],
            lead_html=parsed_priv["lead"],
            banner_actions_html="",
            toc=parsed_priv["toc"],
            article_html=parsed_priv["html"],
            pager=None,
            latest_version=latest,
            include_dialog=False,
        )

        license_src = ROOT / "docs" / f"license{suffix}"
        license_dir = f"{prefix}license"
        parsed_lic = parse_markdown(license_src.read_text(encoding="utf-8"), "docs", license_dir, lang)
        outputs[pathlib.Path(license_dir) / "index.html"] = render_page(
            lang=lang,
            out_dir=license_dir,
            page_title=f'{parsed_lic["title"]} — OverPoint',
            h1_title=parsed_lic["title"],
            description=s["license_desc"],
            active_section="license",
            page_subpath="license/",
            crumbs=[(s["home"], prefix), (s["license"], None)],
            lead_html=parsed_lic["lead"],
            banner_actions_html="",
            toc=parsed_lic["toc"],
            article_html=parsed_lic["html"],
            pager=None,
            latest_version=latest,
            include_dialog=False,
        )

        # 1. User guide
        guide_src = ROOT / "docs" / f"guide{suffix}"
        guide_dir = f"{prefix}guide"
        parsed = parse_markdown(guide_src.read_text(encoding="utf-8"), "docs", guide_dir, lang)
        outputs[pathlib.Path(guide_dir) / "index.html"] = render_page(
            lang=lang,
            out_dir=guide_dir,
            page_title=f'{parsed["title"]} — OverPoint',
            h1_title=parsed["title"],
            description=s["guide_desc"],
            active_section="guide",
            page_subpath="guide/",
            crumbs=[(s["home"], prefix), (s["guide"], None)],
            lead_html=parsed["lead"],
            banner_actions_html="",
            toc=parsed["toc"],
            article_html=parsed["html"],
            pager=(None, (s["ophtml"], f"{prefix}ophtml/")),
            latest_version=latest,
            include_dialog=True,
        )

        # 2. OPHTML specification (+ redirect from legacy html-format/ on en and ko)
        format_src = ROOT / "docs" / f"ophtml{suffix}"
        format_dir = f"{prefix}ophtml"
        parsed_fmt = parse_markdown(format_src.read_text(encoding="utf-8"), "docs", format_dir, lang)
        outputs[pathlib.Path(format_dir) / "index.html"] = render_page(
            lang=lang,
            out_dir=format_dir,
            page_title=f'{parsed_fmt["title"]} — OverPoint',
            h1_title=parsed_fmt["title"],
            description=s["format_desc"],
            active_section="ophtml",
            page_subpath="ophtml/",
            crumbs=[(s["home"], prefix), (s["ophtml"], None)],
            lead_html=parsed_fmt["lead"],
            banner_actions_html="",
            toc=parsed_fmt["toc"],
            article_html=parsed_fmt["html"],
            pager=((s["guide"], f"{prefix}guide/"), (s["releases"], f"{prefix}releases/")),
            latest_version=latest,
            include_dialog=False,
        )

        if lang in ("en", "ko"):
            legacy_dir = f"{prefix}html-format"
            fragment_map = (
                {
                    "1-문서와-슬라이드": "1-파일과-문서-구조",
                    "2-발표-메모": "3-발표-메모",
                    "3-단계와-이동": "2-단계와-이동",
                    "자료-안에서-이동하기": "키보드-탐색과-url-해시",
                    "4-레이아웃과-원본-편집": "4-실행-환경과-원본-편집",
                    "overpoint의-슬라이드-추가와-삭제": "슬라이드-추가와-삭제",
                    "5-규격-확장": "5-확장성과-버전",
                    "적용-범위": "속성-적용-범위",
                    "알-수-없는-이름": "알-수-없는-이름-처리",
                    "버전": "버전-규칙",
                    "6-기존-자료와의-호환성": "7-기존-자료와의-호환성",
                    "webpoint로-만든-자료": "webpoint-자료-호환성",
                    "사용자-정의-슬라이드-엔진-연동": "6-사용자-정의-슬라이드-엔진-api",
                    "7-발표-전-점검표": "발표-전-점검표",
                    "자료-생성을-위한-요청문": "외부-ai-도구용-요청문",
                }
                if lang == "ko"
                else {
                    "1-document-and-slides": "1-file-and-document-structure",
                    "2-speaker-notes": "3-speaker-notes",
                    "3-steps-and-navigation": "2-steps-and-navigation",
                    "moving-through-a-deck": "keyboard-navigation-and-url-hash",
                    "4-layout-and-source-editing": "4-runtime-and-source-editing",
                    "slides-added-and-removed-by-overpoint": "adding-and-removing-slides",
                    "5-growing-the-format": "5-extensibility-and-versioning",
                    "scopes": "attribute-scopes",
                    "versions": "version-rules",
                    "6-compatibility-with-existing-decks": "7-compatibility-with-existing-decks",
                    "integrating-a-custom-slide-engine": "6-custom-slide-engine-api",
                    "7-preflight-checklist": "preflight-checklist",
                    "prompt-for-generating-a-deck": "prompt-for-external-ai-tools",
                }
            )
            outputs[pathlib.Path(legacy_dir) / "index.html"] = render_redirect(
                lang=lang,
                target_rel="../ophtml/",
                canonical_url=f"{SITE_ORIGIN}/{format_dir}/",
                title=f'{parsed_fmt["title"]} — OverPoint',
                fragment_map=fragment_map,
            )

        # 3. Individual release notes pages + Releases index
        release_cards = []
        for idx, ver in enumerate(versions):
            rel_src = ROOT / "releases" / f"{ver}{suffix}"
            if not rel_src.exists():
                rel_src = ROOT / "releases" / f"{ver}.md"
            rel_dir = f"{prefix}releases/{ver}"
            parsed_rel = parse_markdown(rel_src.read_text(encoding="utf-8"), "releases", rel_dir, lang)

            dmg_rel = f"downloads/OverPoint-{ver}.dmg"
            sha_rel = f"downloads/OverPoint-{ver}.dmg.sha256"
            icons_rel = rel_url(rel_dir, "assets/icons.svg")
            actions = []
            if (ROOT / dmg_rel).is_file():
                actions.append(
                    f'<a class="button primary" href="{escape(rel_url(rel_dir, dmg_rel), quote=True)}">'
                    f'<svg aria-hidden="true" class="icon"><use href="{icons_rel}#apple"></use></svg>'
                    f'{escape(s["download_dmg"], quote=False)} ({ver})</a>'
                )
            if (ROOT / sha_rel).is_file():
                actions.append(
                    f'<a class="button secondary" href="{escape(rel_url(rel_dir, sha_rel), quote=True)}">'
                    f'<svg aria-hidden="true" class="icon"><use href="{icons_rel}#down"></use></svg>'
                    f'{escape(s["checksum"], quote=False)}</a>'
                )

            older_ver = versions[idx + 1] if idx + 1 < len(versions) else None
            newer_ver = versions[idx - 1] if idx > 0 else None
            prev_link = (f"OverPoint {newer_ver}", f"{prefix}releases/{newer_ver}/") if newer_ver else (s["all_releases"], f"{prefix}releases/")
            next_link = (f"OverPoint {older_ver}", f"{prefix}releases/{older_ver}/") if older_ver else (s["guide"], f"{prefix}guide/")

            outputs[pathlib.Path(rel_dir) / "index.html"] = render_page(
                lang=lang,
                out_dir=rel_dir,
                page_title=f'{parsed_rel["title"]} — {s["releases"]} — OverPoint',
                h1_title=parsed_rel["title"],
                description=strip_markdown_inline(parsed_rel["lead_raw"]) or s["releases_desc"],
                active_section="releases",
                page_subpath=f"releases/{ver}/",
                crumbs=[(s["home"], prefix), (s["releases"], f"{prefix}releases/"), (f"v{ver}", None)],
                lead_html=parsed_rel["lead"],
                banner_actions_html=" ".join(actions),
                toc=parsed_rel["toc"],
                article_html=parsed_rel["html"],
                pager=(prev_link, next_link),
                latest_version=latest,
                include_dialog=False,
            )

            # Build card entry for the releases index page
            idx_dir = f"{prefix}releases"
            idx_icons = rel_url(idx_dir, "assets/icons.svg")
            idx_ctx = {"source_dir": "releases", "out_dir": idx_dir, "lang": lang, "figure_count": 0}
            badge = f'<span class="doc-badge">{escape(s["latest"], quote=False)}</span>' if idx == 0 else ""
            card_links = [
                f'<a class="release-card-link" href="{escape(rel_url(idx_dir, f"{prefix}releases/{ver}/"), quote=True)}">'
                f'{escape(s["read_notes"], quote=False)}'
                f'<svg aria-hidden="true" class="icon"><use href="{idx_icons}#arrow"></use></svg></a>'
            ]
            if (ROOT / dmg_rel).is_file():
                card_links.append(
                    f'<a class="release-card-link" href="{escape(rel_url(idx_dir, dmg_rel), quote=True)}">'
                    f'<svg aria-hidden="true" class="icon"><use href="{idx_icons}#down"></use></svg>'
                    f'OverPoint-{ver}.dmg</a>'
                )
            if (ROOT / sha_rel).is_file():
                card_links.append(
                    f'<a class="release-card-link" href="{escape(rel_url(idx_dir, sha_rel), quote=True)}">'
                    f'{escape(s["checksum"], quote=False)}</a>'
                )
            card_lead_html = render_inline(parsed_rel["lead_raw"], idx_ctx) if parsed_rel["lead_raw"] else ""
            card_lead = f"<p>{card_lead_html}</p>" if card_lead_html else ""
            release_cards.append(
                '<section class="release-card">'
                '<div class="release-card-head">'
                f'<h2><a class="release-card-link" href="{escape(rel_url(idx_dir, f"{prefix}releases/{ver}/"), quote=True)}">{escape(parsed_rel["title"], quote=False)}</a></h2>'
                f"{badge}"
                "</div>"
                f"{card_lead}"
                f'<div class="release-card-links">{"".join(card_links)}</div>'
                "</section>"
            )

        idx_dir = f"{prefix}releases"
        outputs[pathlib.Path(idx_dir) / "index.html"] = render_page(
            lang=lang,
            out_dir=idx_dir,
            page_title=f'{s["releases_title"]} — OverPoint',
            h1_title=s["releases_title"],
            description=s["releases_desc"],
            active_section="releases",
            page_subpath="releases/",
            crumbs=[(s["home"], prefix), (s["releases"], None)],
            lead_html=escape(s["releases_lead"], quote=False),
            banner_actions_html="",
            toc=[],
            article_html='<div class="release-list">\n' + "\n".join(release_cards) + "\n</div>",
            pager=((s["ophtml"], f"{prefix}ophtml/"), (s["guide"], f"{prefix}guide/")),
            latest_version=latest,
            include_dialog=False,
        )

    outputs[pathlib.Path("404.html")] = render_404(latest)
    outputs[pathlib.Path("sitemap.xml")] = render_sitemap(versions)
    return outputs


class PageInspector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.refs = []
        self.noindex = False
        self.json_ld = []
        self._in_ld = False
        self._ld_buf = []

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        if "id" in attr_map and attr_map["id"]:
            self.ids.add(attr_map["id"])
        for key in ("href", "src", "poster"):
            if key in attr_map and attr_map[key]:
                self.refs.append((tag, key, attr_map[key]))
        if tag == "meta":
            if attr_map.get("property") == "og:image" and attr_map.get("content"):
                self.refs.append((tag, "content", attr_map["content"]))
            if attr_map.get("name") == "robots" and "noindex" in (attr_map.get("content") or "").lower():
                self.noindex = True
        if tag == "script" and (attr_map.get("type") or "").lower() == "application/ld+json":
            self._in_ld = True
            self._ld_buf = []

    def handle_data(self, data):
        if self._in_ld:
            self._ld_buf.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._in_ld:
            self.json_ld.append("".join(self._ld_buf))
            self._in_ld = False
            self._ld_buf = []


def validate_site(generated_paths):
    """Validates internal links, heading/example fragments, posters, SVG icons, JSON-LD, robots.txt, and sitemap.xml."""
    home_pages = [
        ROOT / "index.html",
        ROOT / "ko" / "index.html",
        ROOT / "ja" / "index.html",
        ROOT / "zh-Hans" / "index.html",
        ROOT / "fr" / "index.html",
        ROOT / "de" / "index.html",
    ]
    html_generated = [ROOT / p for p in generated_paths if p.suffix == ".html"]
    pages_to_check = [p for p in home_pages if p.is_file()] + html_generated
    example_pages = sorted((ROOT / "examples").glob("*.html")) if (ROOT / "examples").is_dir() else []
    parsed_pages = {}
    example_ids = {}
    errors = []

    icons_file = (ROOT / "assets" / "icons.svg").resolve()
    icon_symbols = set()
    if icons_file.is_file():
        svg_root = ET.parse(icons_file).getroot()
        icon_symbols = {el.attrib["id"] for el in svg_root.iter() if "id" in el.attrib}

    for path in pages_to_check:
        if not path.is_file():
            errors.append(f"Missing page: {path.relative_to(ROOT)}")
            continue
        inspector = PageInspector()
        inspector.feed(path.read_text(encoding="utf-8"))
        parsed_pages[path.resolve()] = inspector
        for idx, raw_ld in enumerate(inspector.json_ld, 1):
            try:
                json.loads(raw_ld)
            except ValueError as exc:
                errors.append(f"{path.relative_to(ROOT)}: invalid JSON-LD block #{idx}: {exc}")

    for ex in example_pages:
        inspector = PageInspector()
        inspector.feed(ex.read_text(encoding="utf-8"))
        example_ids[ex.resolve()] = inspector.ids

    for path, inspector in parsed_pages.items():
        rel_page = path.relative_to(ROOT)
        page_dir = path.parent
        for tag, attr, raw in inspector.refs:
            if raw.startswith("https://github.com/OverPointApp/overpointapp.github.io/issues"):
                errors.append(f"{rel_page}: use the local support page for feedback")
                continue
            if GH_BLOB_PREFIX in raw or GH_TREE_PREFIX in raw:
                errors.append(f"{rel_page}: still links to GitHub source view: {raw}")
                continue
            parsed = urlsplit(raw)
            if parsed.scheme in ("mailto", "data"):
                continue
            if parsed.scheme in ("http", "https"):
                if raw == SITE_ORIGIN or raw.startswith(SITE_ORIGIN + "/"):
                    site_rel = unquote(parsed.path).lstrip("/")
                    candidate = (ROOT / site_rel).resolve() if site_rel else ROOT.resolve()
                    target_file = candidate / "index.html" if candidate.is_dir() else candidate
                    if not target_file.exists():
                        errors.append(f"{rel_page}: broken {attr} -> {raw} (missing {target_file})")
                continue
            frag = unquote(parsed.fragment)
            base = unquote(parsed.path)
            if not base:
                target_file = path
            elif base.startswith("/"):
                candidate = (ROOT / base.lstrip("/")).resolve()
                target_file = candidate / "index.html" if candidate.is_dir() else candidate
            else:
                candidate = (page_dir / base).resolve()
                if candidate.is_dir():
                    target_file = candidate / "index.html"
                else:
                    target_file = candidate
            if not target_file.exists():
                errors.append(f"{rel_page}: broken {attr} -> {raw} (missing {target_file})")
                continue
            if tag == "use" and target_file == icons_file:
                if not frag or frag not in icon_symbols:
                    errors.append(f"{rel_page}: broken SVG icon #{frag} in {raw}")
                continue
            if frag and target_file in parsed_pages:
                if frag not in parsed_pages[target_file].ids:
                    errors.append(f"{rel_page}: broken fragment #{frag} in {raw}")
            elif frag and target_file in example_ids:
                if not frag.isdigit() and frag not in example_ids[target_file]:
                    errors.append(f"{rel_page}: broken example fragment #{frag} in {raw}")

    robots_path = ROOT / "robots.txt"
    if not robots_path.is_file():
        errors.append("Missing robots.txt")
    elif f"Sitemap: {SITE_ORIGIN}/sitemap.xml" not in robots_path.read_text(encoding="utf-8"):
        errors.append("robots.txt: missing Sitemap declaration")

    sitemap_path = ROOT / "sitemap.xml"
    if not sitemap_path.is_file():
        errors.append("Missing sitemap.xml")
    else:
        try:
            sm_root = ET.fromstring(sitemap_path.read_text(encoding="utf-8"))
            ns = {
                "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
                "xhtml": "http://www.w3.org/1999/xhtml",
            }
            locs = [el.text or "" for el in sm_root.findall("sm:url/sm:loc", ns)]
            if not locs:
                errors.append("sitemap.xml: contains 0 <loc> entries")
            for loc in locs:
                if not (loc == f"{SITE_ORIGIN}/" or loc.startswith(SITE_ORIGIN + "/")):
                    errors.append(f"sitemap.xml: unexpected origin in <loc> {loc}")
                    continue
                rel = unquote(urlsplit(loc).path).lstrip("/")
                candidate = (ROOT / rel).resolve() if rel else ROOT.resolve()
                target_file = candidate / "index.html" if candidate.is_dir() else candidate
                if not target_file.is_file():
                    errors.append(f"sitemap.xml: missing page for {loc}")
                elif target_file in parsed_pages and parsed_pages[target_file].noindex:
                    errors.append(f"sitemap.xml: includes noindex page {loc}")
        except ET.ParseError as exc:
            errors.append(f"sitemap.xml: XML parse error: {exc}")

    return errors


def main():
    check_only = "--check" in sys.argv
    outputs = build_all()
    stale = []

    for rel_path, content in sorted(outputs.items()):
        dest = ROOT / rel_path
        existing = dest.read_text(encoding="utf-8") if dest.is_file() else None
        if check_only:
            if existing != content:
                stale.append(str(rel_path))
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")

    if check_only and stale:
        for item in stale:
            print(f"Out of date: {item}", file=sys.stderr)
        print("Run `python3 scripts/build-docs.py` to regenerate documentation pages.", file=sys.stderr)
        return 1

    errors = validate_site(list(outputs.keys()))
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    action = "Checked" if check_only else "Built"
    print(f"{action} {len(outputs)} documentation pages with 0 broken links.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
