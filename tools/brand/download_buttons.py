#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Mika authors
"""生成 README 顶部的「下载安卓版」大按钮,每种语言一对亮/暗主题 SVG。

  docs/media/readme/download.<语言>.light.svg   GitHub 亮色主题:墨黑按钮
  docs/media/readme/download.<语言>.dark.svg    GitHub 暗色主题:米白按钮,淡绿光

颜色取自标志(build_icons.py 的 BACKGROUND / MARK)加安卓绿。README 里这样用:
  <picture><source media="(prefers-color-scheme: dark)" srcset="….dark.svg" /><img src="….light.svg" /></picture>
文件名里的语言段让 ReadmeTranslationsTest 把各语言的按钮当成同一张图。
加语言或改文案只改 TEXT,再跑一遍:python3 tools/brand/download_buttons.py
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "media" / "readme"

INK = "#131317"
CREAM = "#F6F4EF"
ANDROID_GREEN = "#3DDC84"

FONT = ("-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Hiragino Sans GB','Microsoft YaHei',"
        "'Noto Sans CJK SC','Noto Sans',Tahoma,Helvetica,Arial,sans-serif")

# 语言 -> (上面的小字, 大字);大字后面统一跟一个弱化的 APK
TEXT = {
    "en": ("DOWNLOAD FOR", "Android"),
    "zh-CN": ("免费下载", "安卓版"),
    "zh-Hant": ("免費下載", "Android 版"),
    "ja": ("無料ダウンロード", "Android 版"),
    "ko": ("무료 다운로드", "Android용"),
    "es": ("DESCARGAR PARA", "Android"),
    "pt": ("BAIXAR PARA", "Android"),
    "tr": ("ÜCRETSİZ İNDİR", "Android"),
    "vi": ("TẢI VỀ CHO", "Android"),
    "ru": ("СКАЧАТЬ ДЛЯ", "Android"),
    "id": ("UNDUH UNTUK", "Android"),
    "ar": ("تنزيل مجاني", "Android"),
    "fa": ("دانلود رایگان", "Android"),
}

THEMES = {
    "light": dict(top="#26262C", bottom="#0E0E11", edge="rgba(255,255,255,.14)", sheen=".10",
                  text=CREAM, sub_opacity=".62", chip=ANDROID_GREEN, robot="#0E0E11",
                  arrow_bg="rgba(255,255,255,.08)", arrow=CREAM,
                  shadow="#000", shadow_opacity=".28", shadow_dy="6", shadow_blur="7"),
    "dark": dict(top="#FFFFFF", bottom="#E9E5DC", edge="rgba(255,255,255,.9)", sheen="0",
                 text=INK, sub_opacity=".55", chip=INK, robot=ANDROID_GREEN,
                 arrow_bg="rgba(19,19,23,.07)", arrow=INK,
                 shadow=ANDROID_GREEN, shadow_opacity=".30", shadow_dy="0", shadow_blur="9"),
}


def robot(cx: float, cy: float, color: str, eye: str) -> str:
    """简笔安卓机器人头:半圆脑袋、两根天线、两只眼。"""
    r = 15
    return (f'<path fill="{color}" d="M{cx - r},{cy + 6} a{r},{r} 0 0 1 {2 * r},0 z"/>'
            f'<path stroke="{color}" stroke-width="2.4" stroke-linecap="round" '
            f'd="M{cx - 8},{cy - 10} l-4,-6 M{cx + 8},{cy - 10} l4,-6"/>'
            f'<circle cx="{cx - 6}" cy="{cy - 1}" r="2" fill="{eye}"/>'
            f'<circle cx="{cx + 6}" cy="{cy - 1}" r="2" fill="{eye}"/>')


def button(lang: str, theme: str) -> str:
    t = THEMES[theme]
    small, big = TEXT[lang]
    # 拉丁、西里尔大写字母拉开字距;阿拉伯、波斯文拉开会断开连写,不拉
    spacing = {"ar": "0", "fa": "0", "zh-CN": "1", "zh-Hant": "1", "ja": "1", "ko": "1"}.get(lang, "1.6")
    width, height = 400, 120                 # 画布,给阴影留边
    x, y, w, h = 16, 10, 368, 88             # 按钮本体
    cy = y + h / 2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">
  <title>{small} {big} APK</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['top']}"/><stop offset="1" stop-color="{t['bottom']}"/></linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="{t['sheen']}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <filter id="shadow" x="-10%" y="-20%" width="120%" height="160%"><feDropShadow dx="0" dy="{t['shadow_dy']}" stdDeviation="{t['shadow_blur']}" flood-color="{t['shadow']}" flood-opacity="{t['shadow_opacity']}"/></filter>
  </defs>
  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="url(#bg)" filter="url(#shadow)"/>
  <rect x="{x}" y="{y}" width="{w}" height="{h / 2}" rx="22" fill="url(#sheen)"/>
  <rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="21.5" fill="none" stroke="{t['edge']}"/>
  <circle cx="{x + 50}" cy="{cy}" r="28" fill="{t['chip']}"/>
  {robot(x + 50, cy + 3, t['robot'], t['chip'])}
  <text x="{x + 96}" y="{cy - 9}" font-family="{FONT}" font-size="12.5" font-weight="600" letter-spacing="{spacing}" fill="{t['text']}" fill-opacity="{t['sub_opacity']}">{small}</text>
  <text x="{x + 95}" y="{cy + 22}" font-family="{FONT}" font-size="{32 if big == 'Android' else 30}" font-weight="700" letter-spacing="-.4" fill="{t['text']}">{big}<tspan dx="10" font-size="15" font-weight="600" fill-opacity=".55" letter-spacing=".8">APK</tspan></text>
  <circle cx="{x + w - 44}" cy="{cy}" r="22" fill="{t['arrow_bg']}"/>
  <path fill="none" stroke="{t['arrow']}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" d="M{x + w - 44},{cy - 10} v17 M{x + w - 51},{cy + 1} l7,7 l7,-7 M{x + w - 53},{cy + 12} h18"/>
</svg>
"""


def main() -> None:
    for lang in TEXT:
        for theme in THEMES:
            path = OUT / f"download.{lang}.{theme}.svg"
            path.write_text(button(lang, theme), encoding="utf-8")
            print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
