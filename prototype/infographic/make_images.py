"""【試作】data.json の内容を template.html に流し込み、1200x630のPNGとして保存する。

使い方: python prototype/infographic/make_images.py
事前に Tailwind で style.css から tailwind.css を書き出しておく。
"""

import json
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent

# 文字が枠からはみ出した場所と、書体が読み込めたかを調べる
CHECK = """() => {
  const out = [];
  for (const el of document.querySelectorAll("body *")) {
    const r = el.getBoundingClientRect();
    if (r.width && (r.left < 0 || r.right > 1200 || r.bottom > 630)) out.push("画像の外: " + el.textContent.slice(0, 20));
    if (r.width && (el.scrollWidth > el.clientWidth + 1) && el.clientWidth) out.push("横はみ出し: " + el.textContent.slice(0, 20));
  }
  const main = document.querySelector("main:not([hidden])"), foot = document.querySelector("footer");
  if (main.lastElementChild.getBoundingClientRect().bottom > foot.getBoundingClientRect().top) out.push("出典欄との重なり");
  // 文字が多いと出典欄が下へ押される。下の余白が40pxより減っていたら詰め込みすぎ
  if (foot.getBoundingClientRect().bottom > 591) out.push("文字が多すぎて、出典欄が押し下げられている");
  let last = 0;
  for (const el of main.children) {
    const r = el.getBoundingClientRect();
    if (r.top < last) out.push("部品どうしの重なり: " + el.textContent.trim().slice(0, 20));
    last = r.bottom;
  }
  return out;
}"""


def main():
    template = (HERE / "template.html").read_text(encoding="utf-8")
    css = (HERE / "tailwind.css").read_text(encoding="utf-8")
    items = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
    with sync_playwright() as p:
        # すでに入っているブラウザを使う（手元はEdge、GitHub ActionsはChrome）
        browser = p.chromium.launch(channel=os.environ.get("BROWSER", "msedge"))
        for item in items:
            # 前の記事のデータが残らないよう、記事ごとに新しいページを開く
            page = browser.new_page(viewport={"width": 1200, "height": 630})
            # 「<」を置き換え、データの中の文字がHTMLのタグとして働かないようにする
            data = json.dumps(item, ensure_ascii=False).replace("<", "\\u003c")
            page.set_content(template.replace("/*__CSS__*/", css).replace("/*__DATA__*/", data))
            page.evaluate("document.fonts.ready")
            problems = page.evaluate(CHECK)
            page.screenshot(path=HERE / f"{item['id']}.png")
            page.close()
            print(f"{item['id']}.png", "OK" if not problems else problems)
        browser.close()


if __name__ == "__main__":
    main()
