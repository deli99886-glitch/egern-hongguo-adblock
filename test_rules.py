import re, yaml, sys

d = yaml.safe_load(open("/root/hg-adblock/egern/hongguo-adblock.yaml"))

def match(host):
    h = host.lower()
    for r in d["rules"]:
        t, b = next(iter(r.items()))
        m = b["match"]
        if t == "domain" and h == m:
            return b["policy"]
        if t == "domain_suffix" and (h == m or h.endswith("." + m)):
            return b["policy"]
        if t == "domain_keyword" and m in h:
            return b["policy"]
        if t == "domain_regex" and re.search(m, h):
            return b["policy"]
    return "NO-MATCH"

cases = {
    # 应拦
    "log-api.pangolin-sdk-toutiao.com": "REJECT",
    "api-access.pangolin-sdk-toutiao.com": "REJECT",
    "pglstatp-toutiao.com": "REJECT",
    "p3-ad-sign.byteimg.com": "REJECT",
    "p6-ad-sign.byteimg.com": "REJECT",
    "zlink.ugsdk.cn": "REJECT",
    "ads3-normal.zijieapi.com": "REJECT",
    "ads5-normal.zijieapi.com": "REJECT",
    "mon.toutiaocloud.net": "REJECT",
    "i.snssdk.com": "REJECT",
    "is.snssdk.com": "REJECT",
    "log3-applog.fqnovel.com": "REJECT",
    "mon3-misc.fqnovel.com": "REJECT",
    # 不应误伤
    "v3-dy-o.douyinvod.com": "NO-MATCH",
    "p3-sign.douyinpic.com": "NO-MATCH",
    "api5-normal-c-lf.amemv.com": "NO-MATCH",
    "www.zijieapi.com": "NO-MATCH",
    "sf1-cdn-tos.douyinstatic.com": "NO-MATCH",
    "lf3-static.bytednsdoc.com": "NO-MATCH",
}

fail = 0
for h, want in cases.items():
    got = match(h)
    flag = "ok " if got == want else "FAIL"
    if got != want:
        fail += 1
    print(f"{flag} {h:40} -> {got:9} (want {want})")
print("\nALL PASS" if not fail else f"\n{fail} FAILED")
sys.exit(1 if fail else 0)
