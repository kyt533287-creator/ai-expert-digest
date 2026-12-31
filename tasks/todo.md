# AI Expert Digest 作業計画

- [x] 全フィードの生存確認、Geminiモデルの提供状況の確認
- [x] sources.json / requirements.txt / .gitignore
- [x] scripts/generate_digest.py（取得・要約・HTML生成）
- [x] .github/workflows/daily_digest.yml
- [x] 検証：実フィード取得、模擬AIでの要約、失敗時の挙動、タブ、PC・スマホ・ダーク表示
- [x] GitHub Secrets に GEMINI_API_KEY を登録（ユーザー作業）
- [x] Actions を手動実行し、本物のGeminiで要約を確認
- [x] リポジトリを公開し、GitHub Pages を有効化（https://kyt533287-creator.github.io/ai-expert-digest/）

## レビュー（2026-12-31）

- 取得：RSSのある14ソース中12件が成功。
- Lawfare：403。サイト側のボット対策によるもので、回避はしない。
- CSIS：指定URLが404。https://www.csis.org/rss.xml は存在するが、中身が2016年の記事のため不採用。
- gemini-2.5-flash：新規ユーザーには提供終了（404）。gemini-3.5-flash-lite に変更。
- Actions上で実行に成功（14件中13件を要約）。Actionsからは Jan Leike と Adam Tooze のフィードも403で取得できない。

## リニューアル（2026-12-31）：1カラムのニュースリーダー型

- [x] 事実の抽出 → 原文と照合 → 照合済みの事実だけで執筆、の2段階方式に変更
- [x] 目次、既読ボタン、ざっくり言うと、深掘り解説、用語集を追加
- [x] テストデータと4記事の試作で確認し、本番に反映
- [ ] 上位モデル（gemini-3.8-flash）との比較（事実のつなぎ間違い、直訳調の改善）
- [ ] 国際情勢・法律の情報源を補充

## わかりやすさと既読管理の改善（2026-12-31）

- [x] 配信文が短い記事は、記事のページとリンク先も読んで材料にする（robots.txt で断られたら読まない）
- [x] 「まず知っておきたいこと」欄、予備知識のない読者役AIによる見直し
- [x] 原文にない年・「専門家」という肩書・根拠のない断り書きをプログラムで削除
- [x] 失敗した記事のやり直し、作った解説の保存と再利用（data/digests.json）
- [x] NEW・既読の札、未読件数、「未読だけ表示」

## 調査機関・解説メディアの追加（2026-12-31）

- [x] 「社会・労働」カテゴリを追加
- [x] The Conversation、Pew Research Center：RSSで取得
- [x] 労働政策研究・研修機構（国内・海外）：RSSがないため、記事一覧ページを読む fetch_jil を追加
- [x] 利用条件を確認。出典リンクと引用の範囲で使い、Pewには「翻訳は未確認」の断り書きを表示
- [ ] ニッセイ基礎研究所：公式RSSが403。回避はせず、取得できるようになれば自動で載る状態にしてある
