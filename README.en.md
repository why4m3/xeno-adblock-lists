# xeno-ads.dat

[Русский](README.md) · [Download](https://github.com/why4m3/xeno-adblock-lists/releases/latest/download/xeno-ads.dat) · [Latest report](https://github.com/why4m3/xeno-adblock-lists/blob/release/stats.md) · [Report a domain](https://github.com/why4m3/xeno-adblock-lists/issues/new?template=domain.md)

A geosite file for Xray and Hysteria 2 with extra coverage of Russian ad networks and mobile trackers. The allowlist keeps common email redirects, banking deep links, payment flows and seller dashboards usable.

## Choose a tag

| Tag | Main source | When to use it |
|---|---|---|
| `ads` | HaGeZi Multi PRO | Start here for everyday use. |
| `ads-strict` | HaGeZi PRO++ | More aggressive filtering. Some affiliate links may stop working. |

Both tags include v2fly category-ads-all and plain domain rules from RU AdList. The same [allowlist](config/allowlist.txt) applies to both. One download contains both tags.

## Install

Download the file and checksum from the [same release](https://github.com/why4m3/xeno-adblock-lists/releases/latest). On Linux, run `sha256sum -c xeno-ads.dat.sha256sum` in the download directory before installing.

### Xray and 3x-ui

Place the file next to `geosite.dat` (usually `/usr/local/x-ui/bin/` for 3x-ui). Add the following rule near the top of `routing.rules`. Use the tag of your existing blackhole outbound in place of `blocked` if it differs.

```json
{
  "type": "field",
  "domain": ["ext:xeno-ads.dat:ads"],
  "outboundTag": "blocked"
}
```

Remove any overlapping `geosite:category-ads-all` rule so it cannot block allowlisted hosts. For IP-only destinations, inbound sniffing can recover the domain when it is visible. Example inbound setting:

```json
{ "sniffing": { "enabled": true, "destOverride": ["http", "tls", "quic"], "routeOnly": true } }
```

### Hysteria 2

Place the file at the path below. Merge the reject rule into your existing ACL before any catch-all rule.

```yaml
acl:
  inline:
    - reject(geosite:ads)
    - direct(all)
  geosite: /etc/hysteria/xeno-ads.dat
```

Check your geodata update settings so the default geosite download does not overwrite your custom file. Restart the service after replacing the file.

### Updates

The build is scheduled daily at 12:17 UTC. Unchanged builds may be skipped. The [release branch](https://github.com/why4m3/xeno-adblock-lists/tree/release) tracks the latest published files. The project keeps 14 releases. For unattended updates, see the [Linux shell example](README.md#автообновление). Adjust the paths and service name, test the configuration and keep a backup before replacing a working file.

## Diagnose a broken site

Run from the repository root with Python 3 and the exact file your server uses:

```sh
python3 scripts/check_host.py /usr/local/x-ui/bin/xeno-ads.dat ads.adfox.ru app.adjust.com
```

The script prints one matching rule for each host and tag. `нет совпадений` means no match. A parent rule like `domain:adfox.ru` also covers subdomains. A `full:` rule matches only the exact host. If neither tag matches, check other routing and DNS filters.

[Open an issue](https://github.com/why4m3/xeno-adblock-lists/issues/new) with the hostname, tag, release, client version and symptoms. Omit private URLs, credentials and full configurations. For a pull request, explain the exception in [allowlist.txt](config/allowlist.txt) and add a regression check in [critical.txt](config/critical.txt) when appropriate. Allowing one host may remove an entire parent rule.

## Reproduce the comparison

Download `xeno-ads.dat`, `v2fly-ads.txt`, `sample-v1.txt` and `critical.txt` from the same release into `build/publish/`. Releases before sample v1 lack these inputs.

```sh
python3 scripts/compare.py build/publish
```

The [report](https://github.com/why4m3/xeno-adblock-lists/blob/release/stats.md) compares both compiled tags with the v2fly source before allowlisting. It lists sample misses and critical matches. The goal for critical matches is zero.

[Sample v1](config/sample-v1.txt) has 45 distinct hosts from an earlier Xray routing test and 11 additional advertising and analytics hosts. The original October sample could not be fully recovered. The [historical comparison](README.md#сравнение-списков) also includes Loyalsoldier, whose category-ads-all differs from v2fly's. Treat the results separately.

These offline counts describe rule matches. Several hosts may share one parent rule. Domain filtering cannot distinguish URL paths, hide page elements or reliably separate ads served from the same host as content. Encrypted Client Hello can hide the intended hostname.

## Build and test

On Linux with Bash, Python 3, Git, Go 1.25.12 or later and standard coreutils:

```sh
python3 -m unittest discover -s tests
scripts/build.sh
```

Output goes to `build/publish/`. For a fresh download of all sources, use a new output directory, for example `OUT="$(mktemp -d)" scripts/build.sh`. The build checks source sizes and critical hosts before and after compilation. The release workflow also tests routing with Xray.

## License

Original project code is licensed under [GNU GPL version 3 only](LICENSE). See [NOTICE.md](NOTICE.md) for third-party list licenses, attribution and changes.
