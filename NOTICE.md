# Source credits and licensing

The original build scripts, tests and workflow in [xeno-adblock-lists](https://github.com/why4m3/xeno-adblock-lists) are licensed under [GNU GPL version 3 only](LICENSE) (SPDX: GPL-3.0-only). Copyright 2026 why4m3.

The release data contains third-party material. Keep the upstream notices and check the terms below before redistributing it. The code license does not relicense third-party inputs.

- [HaGeZi DNS Blocklists](https://github.com/hagezi/dns-blocklists) by HaGeZi, [GPLv3](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE). The build imports Multi PRO and PRO++ wildcard domains into separate tags. The GPL text accompanies the release in LICENSE.
- [RU AdList](https://github.com/easylist/ruadlist/blob/master/advblock.txt) by the RU AdList contributors, including Akuma (DemonSat), denis-ovs, Radik245, Lain_13 and dimisa, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Only plain domain rules from [adservers.txt](https://github.com/easylist/ruadlist/blob/master/advblock/adservers.txt) are converted. Rules with URL paths, options and exceptions are omitted.
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community), [MIT](https://github.com/v2fly/domain-list-community/blob/master/LICENSE). The build includes category-ads-all, drops attributes during parsing and publishes the original text snapshot as v2fly-ads.txt. The compiler comes from the same project.

Each tag merges and deduplicates entries, removes rules that match the project allowlist and compiles the result into geosite format. See stats.json for input URLs and the repository's config/ and scripts/ directories for the transformation.

## v2fly/domain-list-community license

MIT License

Copyright (c) 2018-2019 V2Ray

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
