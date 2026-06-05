---
name: hotspot-collector-wechat
description: Operate Hotspot Collector WeChat public-account collection through local WeWe RSS. Use for collect:wechat, company-wechat-rss setup, WeWe RSS dashboard/API, feed catalogs, company account mapping, WeChat RSS health, or WeChat adapter changes in E:\Project\hotspot-collector.
---

# Hotspot Collector WeChat

Use this skill for WeChat public-account collection in `E:\Project\hotspot-collector`.

## Commands

```text
npm.cmd run collect:wechat
npm.cmd run collect:subscriptions
npm.cmd run collect:all
```

For the local WeWe RSS wrapper:

```text
cd E:\Project\hotspot-collector\company-wechat-rss
powershell -ExecutionPolicy Bypass -File .\scripts\prepare_wewe_rss_runtime.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\start_wewe_rss.ps1
python .\company_wechat_rss.py list-feeds --output .\output\feed_catalog.json
python .\company_wechat_rss.py export-company-data --config .\config\company_accounts.template.json
```

Dashboard:

```text
http://127.0.0.1:4000/dash
```

## Code Anchors

| Need | Start here |
|---|---|
| Main WeChat adapter | `src/adapters/subscriptions/wechat-rss.ts` |
| Subscription coordinator | `src/collectors/subscriptions.ts` |
| WeWe RSS wrapper | `company-wechat-rss/company_wechat_rss.py` |
| Runtime scripts | `company-wechat-rss/scripts/` |
| Feed mapping template | `company-wechat-rss/config/company_accounts.template.json` |
| Config env defaults | `src/config.ts` |

## Data Flow

```text
WeWe RSS local server
  -> /feeds/<feed>.json or /feeds/<feed>.rss
  -> collect:wechat
  -> raw snapshot
  -> normalized SubscriptionItem
  -> source health
```

## Boundaries

- WeWe RSS login is manual QR-code login.
- Do not bypass WeChat access restrictions.
- If no feeds are configured, empty results are expected.
- Exported company data covers available feed article data; reads/likes/comments are not guaranteed.
