# 東海 補助金ナビ（公開サイト）
愛知・岐阜・三重・静岡と国の、中小企業・個人事業主・農家むけ補助金・助成金の一覧。
- データ：subsidies.json（1制度1行）
- 型：template.html（__DATA__ に JSON が入る）
- 作り方：python3 build.py → site/ に index.html ができる
- 公開：Cloudflare Pages（ビルドコマンドなし、出力ディレクトリ site）
- 更新の手順・見回り表は Claude プロジェクトの hojokin-navi/README.md を参照
