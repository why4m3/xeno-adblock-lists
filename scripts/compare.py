"""Compare both compiled tags with the v2fly snapshot from the same build."""
import argparse
from pathlib import Path

import geolib


def sample(path):
    hosts = geolib.read_hosts_file(path)
    if len(hosts) != 56 or len(set(hosts)) != 56 or not all(map(geolib.valid_domain, hosts)):
        raise ValueError("sample-v1 must contain 56 unique domain names")
    return hosts


def evaluate(entries, hosts, critical):
    matcher = geolib.Matcher(entries)
    misses = [h for h in hosts if not matcher.match(h)]
    hits = [h for h in critical if matcher.match(h)]
    return misses, hits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="release assets or build/publish")
    root = parser.parse_args().directory
    hosts = sample(root / "sample-v1.txt")
    critical = geolib.read_hosts_file(root / "critical.txt")
    if not critical or set(critical) & set(hosts):
        parser.error("critical hosts must be present and separate from sample-v1")
    sites = geolib.read_dat(root / "xeno-ads.dat")
    baseline, _ = geolib.parse_geosite_plain((root / "v2fly-ads.txt").read_text(encoding="utf-8"))
    if not baseline:
        parser.error("empty v2fly baseline")
    print("\n## Sample v1\n")
    print("| List | Sample matches | Critical matches |")
    print("|---|---:|---:|")
    details = []
    for name, entries in [("v2fly category-ads-all", baseline),
                          ("ads", sites["ADS"]), ("ads-strict", sites["ADS-STRICT"])]:
        misses, hits = evaluate(entries, hosts, critical)
        print(f"| {name} | {len(hosts)-len(misses)}/{len(hosts)} | {len(hits)}/{len(critical)} |")
        for label, values in [("sample misses", misses), ("critical matches", hits)]:
            if values:
                details.append(f"- {name} ({label}): " + ", ".join(f"`{h}`" for h in values))
    print()
    print("\n".join(details))
    print("\nOffline rule matches only. See NOTICE.md for source credits and licenses.")


if __name__ == "__main__":
    main()
