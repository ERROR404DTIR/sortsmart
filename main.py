#!/usr/bin/env python3
"""Offline search for a user-maintained materials sorting catalogue."""
import argparse, json, sys
from pathlib import Path

DEFAULT={"materials":[
 {"name":"Glass jar","aliases":["jam jar","food jar"],"category":"Edit for your area","notes":"Example entry only; check local collection rules."},
 {"name":"Cardboard box","aliases":["shipping box"],"category":"Edit for your area","notes":"Example entry only; keep local rules up to date."},
 {"name":"Aluminium can","aliases":["drink can"],"category":"Edit for your area","notes":"Example entry only; check local collection rules."}
]}

def validate_catalog(data):
    items=data.get("materials")
    if not isinstance(items,list): raise ValueError("catalogue must contain a materials list")
    seen=set()
    for item in items:
        name=str(item.get("name","")).strip()
        category=str(item.get("category","")).strip()
        if not name or not category: raise ValueError("each material needs a name and category")
        key=name.casefold()
        if key in seen: raise ValueError(f"duplicate material: {name}")
        seen.add(key)
        aliases=item.get("aliases",[])
        if not isinstance(aliases,list): raise ValueError(f"{name}: aliases must be a list")
    return items

def search_materials(data, query):
    items=validate_catalog(data); q=query.casefold().strip()
    if not q: raise ValueError("search query cannot be empty")
    matches=[]
    for item in items:
        terms=[item["name"],*item.get("aliases",[])]
        if any(q in str(term).casefold() for term in terms):
            matches.append({"name":item["name"],"category":item["category"],"notes":item.get("notes","")})
    return matches

def main(argv=None):
    p=argparse.ArgumentParser(description="Search a local materials sorting catalogue.")
    p.add_argument("--catalog",type=Path,default=Path("materials.json"))
    s=p.add_subparsers(dest="command",required=True)
    s.add_parser("init")
    q=s.add_parser("search"); q.add_argument("query")
    s.add_parser("list")
    a=p.parse_args(argv)
    try:
        if a.command=="init":
            if a.catalog.exists(): raise ValueError(f"{a.catalog} already exists")
            a.catalog.write_text(json.dumps(DEFAULT,indent=2),encoding="utf-8")
            print(f"Created {a.catalog}; edit it to match current local rules.")
            return 0
        data=json.loads(a.catalog.read_text(encoding="utf-8")); items=validate_catalog(data)
        results=items if a.command=="list" else search_materials(data,a.query)
        if not results: print("No matching materials."); return 1
        for item in results:
            print(f"{item['name']} — {item['category']}")
            if item.get("notes"): print(f"  {item['notes']}")
        return 0
    except (OSError,UnicodeError,json.JSONDecodeError,ValueError) as exc:
        print(f"error: {exc}",file=sys.stderr); return 2

if __name__=="__main__": raise SystemExit(main())
