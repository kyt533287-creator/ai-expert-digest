"""記事ごとの画像（1200x630のPNG）を作る。generate_digest.py から呼ばれる。

デザインは templates/infographic/ の3つのファイルで決まる。
  template.html … 部品の配置（Tailwind CSS のクラスで書く）
  style.css     … 色と書体の設定
  tailwind.css  … 上の2つから書き出したCSS。直接は編集しない
template.html か style.css を変えたら、次のコマンドで tailwind.css を作り直す（npx = Node Package eXecute）:
  npx @tailwindcss/cli -i templates/infographic/style.css -o templates/infographic/tailwind.css --minify
"""

import json
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

TEMPLATES = Path(__file__).resolve().parent.parent / "templates" / "infographic"

# 文字が枠からはみ出したり、部品が重なったりしていないかを調べる
CHECK = """() => {
  const out = [];
  for (const el of document.querySelectorAll("body *")) {
    const r = el.getBoundingClientRect();
    if (!r.width) continue;
    if (r.left < 0 || r.right > 1200 || r.bottom > 630) out.push("画像の外に出た");
    if (el.clientWidth && el.scrollWidth > el.clientWidth + 1) out.push("横にはみ出した");
  }
  const main = document.querySelector("main:not([hidden])"), foot = document.querySelector("footer");
  // 文字が多いと出典欄が下へ押される。下の余白が40pxより減っていたら詰め込みすぎ
  if (foot.getBoundingClientRect().bottom > 591) out.push("文字が多すぎる");
  let last = 0;
  for (const el of [...main.children, foot]) {
    const r = el.getBoundingClientRect();
    if (r.top < last) out.push("部品が重なった");
    last = r.bottom;
  }
  return [...new Set(out)];
}"""


def make_images(items, folder):
    """items（1件が1枚分のデータ）を画像にする。問題なく作れた画像の id の集まりを返す。"""
    if not items:
        return set()
    template = (TEMPLATES / "template.html").read_text(encoding="utf-8")
    template = template.replace("/*__CSS__*/", (TEMPLATES / "tailwind.css").read_text(encoding="utf-8"))
    folder.mkdir(exist_ok=True)
    made = set()
    with sync_playwright() as p:
        # すでに入っているブラウザを使う（GitHub ActionsはChrome、手元のWindowsはEdge）
        channel = "msedge" if os.name == "nt" else "chrome"
        browser = p.chromium.launch(channel=channel)
        for item in items:
            # 前の記事のデータが残らないよう、記事ごとに新しいページを開く
            page = browser.new_page(viewport={"width": 1200, "height": 630})
            try:
                # 「<」を置き換え、データの中の文字がHTMLのタグとして働かないようにする
                data = json.dumps(item, ensure_ascii=False).replace("<", "\\u003c")
                page.set_content(template.replace("/*__DATA__*/", data))
                page.evaluate("document.fonts.ready")
                problems = page.evaluate(CHECK)
                if problems:
                    print(f"[画像なし] {item['headline']}: {'、'.join(problems)}", file=sys.stderr)
                    continue
                page.screenshot(path=folder / f"{item['id']}.png")
                made.add(item["id"])
            except Exception as error:  # 1枚の失敗で、ほかの画像を止めない
                print(f"[画像なし] {item['headline']}: {error}", file=sys.stderr)
            finally:
                page.close()
        browser.close()
    return made
