import yaml, sys
TYPES = {"domain", "domain_suffix", "domain_keyword", "domain_regex", "ip_cidr", "geoip", "url_regex"}
ok = True
for f in ["/root/hg-adblock/egern/hongguo-adblock.yaml", "/root/hg-adblock/egern/hongguo-adblock-plus.yaml"]:
    d = yaml.safe_load(open(f))
    print(f.split("/")[-1], "| rules:", len(d.get("rules", [])),
          "| rewrites:", len(d.get("url_rewrites") or []), "| mitm:", bool(d.get("mitm")))
    for r in d.get("rules", []):
        if not (isinstance(r, dict) and len(r) == 1):
            print("  BAD outer:", r); ok = False; continue
        t, body = next(iter(r.items()))
        if t not in TYPES:
            print("  UNKNOWN type:", t); ok = False; continue
        if not (isinstance(body, dict) and "match" in body and body.get("policy") in ("REJECT", "DIRECT", "PROXY")):
            print("  BAD body:", r); ok = False
    print("  domain targets:", sum(1 for _ in d.get("rules", [])))
print("ALL OK" if ok else "HAS ERRORS")
sys.exit(0 if ok else 1)
