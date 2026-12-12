#!/usr/bin/env python3
"""Показать совпавшее правило для каждого тега в локальном xeno-ads.dat."""
import argparse
import re

import geolib


def hostname(value):
    try:
        host = value.strip().lower().encode("idna").decode("ascii")
    except UnicodeError:
        raise argparse.ArgumentTypeError("Некорректное доменное имя") from None
    if host.endswith("."):
        host = host[:-1]
    if not geolib.valid_domain(host):
        raise argparse.ArgumentTypeError("Укажите домен без протокола, пути и порта")
    return host


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dat", help="путь к xeno-ads.dat")
    parser.add_argument("hosts", nargs="+", type=hostname, help="одно или несколько имён")
    args = parser.parse_args()
    try:
        tags = geolib.read_dat(args.dat)
        for tag in ("ADS", "ADS-STRICT"):
            if not tags.get(tag):
                parser.error(f"Тег {tag} отсутствует или пуст. Проверьте файл и его SHA-256.")
        for tag in ("ADS", "ADS-STRICT"):
            matcher = geolib.Matcher(tags[tag])
            for host in args.hosts:
                rule = matcher.match(host) or "нет совпадений"
                print(f"{tag.lower()}\t{host}\t{rule}")
    except (OSError, ValueError, IndexError, AttributeError, TypeError, re.error) as error:
        parser.error(f"Не удалось прочитать {args.dat}: {error}")


if __name__ == "__main__":
    main()
