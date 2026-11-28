'''Extract the sales CSV from data/ and check that it is the unchanged export.'''
import hashlib
import zipfile
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
ARCHIVE_PATH = DATA_DIR / "nyc_citywide_annualized_calendar_sales.zip"
CSV_PATH = DATA_DIR / "nyc_citywide_annualized_calendar_sales.csv"
EXPECTED_SHA256 = "623cbf48689edb0ad9324f656cf39100b6dfb64db7c5ea97a44ea711a7d7336b"

if not CSV_PATH.exists():
    with zipfile.ZipFile(ARCHIVE_PATH) as archive:
        archive.extract(CSV_PATH.name, DATA_DIR)

# The checksum is the one recorded in DATA_SOURCE.md, so a mismatch means a different or damaged file.
csv_hash = hashlib.sha256()
with open(CSV_PATH, "rb") as csv_file:
    chunk = csv_file.read(1 << 20)
    while chunk:
        csv_hash.update(chunk)
        chunk = csv_file.read(1 << 20)
assert csv_hash.hexdigest() == EXPECTED_SHA256, "the CSV does not match the checksum in DATA_SOURCE.md"
print("Data ready:", CSV_PATH)
