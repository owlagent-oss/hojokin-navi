"""out/bN.json を subsidies.json と README.md に反映する。使い方: python3 merge.py out/b1.json out/b2.json"""
import json, sys, re
import datetime
TODAY=(datetime.datetime.utcnow()+datetime.timedelta(hours=9)).strftime("%Y-%m-%d")
TAGS={"IT・DX","設備投資","省力化","販路開拓","創業","就農","農業機械","鳥獣対策","賃上げ","人材・働き方","省エネ","物価高騰","事業承継","新事業","融資","地域"}
GYO={"全業種","農業","製造業・物流","団体"}
d=json.load(open('subsidies.json',encoding='utf-8'))
byid={i['id']:i for i in d['items']}
readme=open('README.md',encoding='utf-8').read()
stats={"new":0,"upd":0}
for f in sys.argv[1:]:
    b=json.load(open(f,encoding='utf-8'))
    for u in b.get("updates",[]):
        it=byid.get(u["id"])
        if not it: print("!! unknown id",u["id"]); continue
        s=dict(u.get("set",{}))
        for k in ("id","area","city","added"): s.pop(k,None)
        if "tags" in s: s["tags"]=[t for t in s["tags"] if t in TAGS] or it["tags"]
        if "gyoshu" in s: s["gyoshu"]=[g for g in s["gyoshu"] if g in GYO] or it["gyoshu"]
        it.update(s); it["checked"]=TODAY
        if it.get("status")=="" or it.get("status") not in (None,"随時","予定","要確認"): it.pop("status",None)
        if it.get("status") and it.get("end") and it["status"]=="随時": pass
        stats["upd"]+=1
    for n in b.get("new",[]):
        import os; n=dict(n); n["area"]=os.environ.get("AREA","愛知"); n["added"]=TODAY; n["checked"]=TODAY
        n["tags"]=[t for t in n.get("tags",[]) if t in TAGS] or ["地域"]
        n["gyoshu"]=[g for g in n.get("gyoshu",["全業種"]) if g in GYO] or ["全業種"]
        for k in ("start","end","note","target","summary","org"): n.setdefault(k,"")
        if not n.get("org"): n["org"]=n["city"]
        base=n["id"]; k=2
        while n["id"] in byid: n["id"]=f"{base}-{k}"; k+=1
        if n.get("status") not in ("随時","予定","要確認"): n.pop("status",None)
        d["items"].append(n); byid[n["id"]]=n; stats["new"]+=1
    for x in b.get("missing",[]): print("missing",x)
    for c in b.get("cities",[]):
        memo=c["memo"].replace("|","／")
        pat=re.compile(r"^\| "+re.escape(c["city"])+r" \|.*\|$",re.M)
        if not pat.search(readme): print("!! city not in table",c["city"]); continue
        readme=pat.sub(f"| {c['city']} | {TODAY} | {memo} |",readme)
d["updated"]=TODAY
json.dump(d,open('subsidies.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open('README.md','w',encoding='utf-8').write(readme)
print(stats, "total", len(d["items"]))
