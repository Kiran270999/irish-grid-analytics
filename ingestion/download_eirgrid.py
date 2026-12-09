import re
from pathlib import Path

import requests

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
REPORTS_PAGE = "https://www.eirgrid.ie/grid/system-and-renewable-data-reports"
FILE_PATTERN = r"https://[^\"']*System-Data-Qtr-Hourly-(\d{4})-V(\d+)\.xlsx"


def find_latest_file_url():
    response = requests.get(REPORTS_PAGE, timeout=30)
    response.raise_for_status()

    links = list(re.finditer(FILE_PATTERN, response.text))
    if not links:
        raise RuntimeError("No System-Data-Qtr-Hourly file found on the reports page")

    newest = max(links, key=lambda link: (int(link.group(1)), int(link.group(2))))
    return newest.group(0)


def download(url):
    file_name = url.split("/")[-1]
    target = RAW_DIR / file_name

    if target.exists():
        print(f"Already have {file_name}, skipping download")
        return target

    print(f"Downloading {file_name} ...")
    response = requests.get(url, timeout=120)
    response.raise_for_status()
    target.write_bytes(response.content)
    print(f"Saved to {target} ({len(response.content) / 1_000_000:.1f} MB)")
    return target


if __name__ == "__main__":
    url = find_latest_file_url()
    print(f"Latest file on EirGrid: {url}")
    download(url)