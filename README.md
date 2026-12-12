# 红果去广告 · 短剧 + 漫剧（Egern 模块）

拦截 **红果免费短剧**（iOS `com.phoenix.video` / Android `com.phoenix.read`）和 **红果免费漫剧**（`com.kylin.read`，原「咸柠免费短剧」）的广告与埋点。

两者同属红果品牌、同版本底座（7.4.7.x）、广告同走字节**穿山甲（Pangle）SDK**，所以域名层一套规则两边通用。

## 两个版本

| 版本 | 文件 | MITM | 说明 |
|---|---|---|---|
| 基础版 | `egern/hongguo-adblock.yaml` | 不需要 | 纯域名拦截，导入即用，零证书风险 |
| 进阶版 | `egern/hongguo-adblock-plus.yaml` | 需要 | 基础版全部规则 + 广告接口改写（`/api/ad/` 返回 `{}`） |

## 导入

基础版（推荐先用这个）：

```
https://cdn.jsdelivr.net/gh/deli99886-glitch/egern-hongguo-adblock@main/egern/hongguo-adblock.yaml
```

进阶版：

```
https://cdn.jsdelivr.net/gh/deli99886-glitch/egern-hongguo-adblock@main/egern/hongguo-adblock-plus.yaml
```

Egern → 模块 → 添加 → 粘贴链接。

## 拦的是什么

穿山甲 SDK 主体：

- `domain_keyword: pangolin` — 覆盖 `pangolin-sdk-toutiao{,-b,1}.com`、`pangolin-dsp-toutiao{,-b}.com` 及 `api-access.*` / `log-api.*` 子域
- `domain_suffix: pglstatp-toutiao.com` / `pglstatp-toutiao-b.com`
- `domain_keyword: -ad-sign.byteimg.com` — 广告素材签名域（p3/p6/p9-ad-sign）
- `domain: zlink.ugsdk.cn` — 广告落地跳转
- `domain_regex: ^ads[0-9]+-normal\.zijieapi\.com$` — 字节广告 API，只拦 ads 前缀子域，不碰主域

埋点与上报：

- `mon.toutiaocloud.net` / `.com`
- `i.snssdk.com` / `is.snssdk.com` / `i-lq.snssdk.com` / `is-lq.snssdk.com`
- `applog.fqnovel.com` / `-misc.fqnovel.com`（番茄同体系，红果共用）

## 实测

2026-12-12 逐条验证：

1. **DNS 实测** — 13 个目标域全部解析到字节 CDN（`bytedns1.com` / `cdngslb.com` / `kunluncan.com` 等 CNAME 链），确认是真实 SDK 域而非编造；`pangolin-sdk-toutiao.com` 主域无 A 记录，说明只有子域在用，keyword 拦截正好覆盖。
2. **规则匹配单测** — 19 条用例全过：13 条广告域命中 REJECT，6 条正片/静态域（`douyinvod.com`、`douyinpic.com`、`douyinstatic.com`、`bytednsdoc.com`、`www.zijieapi.com`、`amemv.com`）确认 NO-MATCH，不会误伤正片。

## 注意

- **规则顺序**：客户端从上到下匹配第一条命中的规则。主配置里若有更靠前的宽泛规则（如 `DOMAIN-SUFFIX,snssdk.com,DIRECT`），会抢先命中导致本模块失效。请把模块置于其之前。
- **不写 DIRECT**：本模块只做 REJECT，不改变路由。正片 CDN 与 App API 主域不在拦截列表里，自然走你主配置的路由。若主配置把它们指向代理导致红果变慢，在本地配置加 DIRECT，别写进模块。
- **进阶版风险**：`*.snssdk.com` 是字节 App 主 API 域，解密它有 pinning 风险。若红果打不开 / 一直转圈，删掉 `mitm` 段退回基础版。
- **金币/激励广告**：拦掉广告后，「看广告得金币」入口可能行为异常。把对应域名那几行注释掉即可，其余规则不受影响。
- **验证生效**：Egern 请求记录 → 打开红果 → 看广告域是否显示 REJECT。

## 参考

域名清单交叉参考了社区模块（hongguo-lite / 217heidai adblockfilters / FanQieNovel 系），并逐条 DNS 复核。
