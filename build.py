"""東海 補助金ナビ：subsidies.json を template.html に流し込んで index.html を作る"""
import json, pathlib, sys

base = pathlib.Path(__file__).parent
data = json.loads((base / "subsidies.json").read_text(encoding="utf-8"))

# かんたんチェック：必須項目と日付の形
need = ["id", "area", "name", "max", "rate", "url", "checked", "tags"]
ids = set()
for it in data["items"]:
    for k in need:
        if not it.get(k):
            sys.exit(f"項目が空です: {it.get('id')} の {k}")
    if it["id"] in ids:
        sys.exit(f"id が重複: {it['id']}")
    ids.add(it["id"])
    if it["area"] not in ("国", "愛知", "岐阜", "三重", "静岡"):
        sys.exit(f"area が不正: {it['id']}")
    for k in ("start", "end", "checked", "added"):
        v = it.get(k, "")
        if v and (len(v) != 10 or v[4] != "-" or v[7] != "-"):
            sys.exit(f"日付は YYYY-MM-DD で: {it['id']} の {k}={v}")
    if not it["url"].startswith("https://"):
        sys.exit(f"url は https で: {it['id']}")

html = (base / "template.html").read_text(encoding="utf-8")
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
out = base / "site"; out.mkdir(exist_ok=True)
(out / "index.html").write_text(html, encoding="utf-8")
print(f"OK: {len(data['items'])}件 → index.html")
