"""Write the gift tag entry for make.fun (u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)."""
from pathlib import Path

TEXT = 'To: Whoever keeps moving the elf — From: The elf. Merry Christmas; open carefully, I finally learned where you sleep.'
LIMIT = 120


def main() -> None:
    assert 1 <= len(TEXT) <= LIMIT, len(TEXT)
    assert TEXT.strip()
    assert "\n" not in TEXT
    for needle in ("elf","christmas"):
        assert needle in TEXT.lower(), needle
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    read_back = out.read_text(encoding="utf-8")
    assert read_back == TEXT
    assert 1 <= len(read_back) <= LIMIT
    print(f"Wrote {len(read_back)} characters to {out}")
    print(read_back)


if __name__ == "__main__":
    main()
