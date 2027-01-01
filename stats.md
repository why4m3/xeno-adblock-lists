Файл: `xeno-ads.dat`, 13208209 байт

| тег | записей | domain | full | regexp | keyword |
|---|---|---|---|---|---|
| ads | 242687 | 242622 | 64 | 1 | 0 |
| ads-strict | 285448 | 285384 | 63 | 1 | 0 |

| источник | записей | пропущено при разборе |
|---|---|---|
| [hagezi-pro](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/wildcard/pro-onlydomains.txt) | 241761 | 0 |
| [hagezi-pro-plus](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/wildcard/pro.plus-onlydomains.txt) | 284417 | 0 |
| [ruadlist](https://raw.githubusercontent.com/easylist/ruadlist/master/advblock/adservers.txt) | 1504 | 6274 |
| [v2fly-ads](https://raw.githubusercontent.com/v2fly/domain-list-community/release/category-ads-all.txt) | 906 | 0 |

Критичных хостов проверено: 111

## Sample v1

| List | Sample matches | Critical matches |
|---|---:|---:|
| v2fly category-ads-all | 31/56 | 6/111 |
| ads | 49/56 | 0/111 |
| ads-strict | 51/56 | 0/111 |

- v2fly category-ads-all (sample misses): `yandexadexchange.net`, `mobile.yandexadexchange.net`, `r.mradx.net`, `ad.vk.com`, `api.vungle.com`, `live.chartboost.com`, `sdk.inmobi.com`, `api16-access-sg.pangle.io`, `sf16-fe-tos-sg.i18n-pglstatp.com`, `adsappier.com`, `ssp.rambler.ru`, `ads.betweendigital.com`, `sync.upravel.com`, `ad.adriver.ru`, `content.adriver.ru`, `static.criteo.net`, `bidder.criteo.com`, `analytics.tiktok.com`, `an.facebook.com`, `counter.yadro.ru`, `top100.rambler.ru`, `ad.foxnetworks.com`, `pixel.quantserve.com`, `connect.facebook.net`, `bat.bing.com`
- v2fly category-ads-all (critical matches): `clck.yandex.ru`, `r.mail.ru`, `www.googleadservices.com`, `app.adjust.com`, `api.onesignal.com`, `api.mindbox.ru`
- ads (sample misses): `r.mradx.net`, `ad.vk.com`, `sf16-fe-tos-sg.i18n-pglstatp.com`, `adsappier.com`, `ssp.rambler.ru`, `target.my.com`, `connect.facebook.net`
- ads-strict (sample misses): `r.mradx.net`, `ad.vk.com`, `ssp.rambler.ru`, `target.my.com`, `connect.facebook.net`

Offline rule matches only. See NOTICE.md for source credits and licenses.
