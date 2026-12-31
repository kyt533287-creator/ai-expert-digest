# AI Expert Digest 作業計画

- [x] 全フィードの生存確認、Geminiモデルの提供状況の確認
- [x] sources.json / requirements.txt / .gitignore
- [x] scripts/generate_digest.py（取得・要約・HTML生成）
- [x] .github/workflows/daily_digest.yml
- [x] 検証：実フィード取得、模擬AIでの要約、失敗時の挙動、タブ、PC・スマホ・ダーク表示
- [ ] GitHub Secrets に GEMINI_API_KEY を登録（ユーザー作業）
- [ ] Actions を手動実行し、本物のGeminiで要約を確認
- [ ] GitHub Pages を有効化（非公開リポジトリのままなら有料プランが必要）

## レビュー（2026-12-31）

- 取得：RSSのある14ソース中12件が成功。
- Lawfare：403。サイト側のボット対策によるもので、回避はしない。
- CSIS：指定URLが404。https://www.csis.org/rss.xml は存在するが、中身が2016年の記事のため不採用。
- gemini-2.5-flash：公式の非推奨一覧では2026-12-01に終了。以後は gemini-3.5-flash-lite へ自動転送とのこと。
- 本物のGemini APIとGitHub Actions上での動作は未検証（APIキー未登録のため）。
