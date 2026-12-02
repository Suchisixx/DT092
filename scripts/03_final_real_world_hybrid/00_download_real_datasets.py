"""
Tải bộ dữ liệu khảo sát thực nghiệm thật từ các kho dữ liệu khoa học mở công khai:
1. Zenodo DOI: 10.5281/zenodo.15579213 (Dataset on Phishing Detection Behavior, Communication Intensity, and Security-Related Stress in the Workforce - Cross-listed on Kaggle)
2. Mendeley Data DOI: 10.17632/59tp8sdgr8.2 (Working from home during COVID-19 crisis - A Cyber-Security Culture Assessment Survey across 13 Countries)
3. Zenodo Search API cho các bộ dữ liệu khảo sát bổ trợ về Information Security Culture / Phishing Behavior.
"""

import json
from pathlib import Path
import ssl
import urllib.request

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

ctx = ssl.create_default_context()
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AcademicResearch/1.0",
    "Accept": "application/json, text/plain, */*",
}


def fetch_json(url: str):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=25, context=ctx) as resp:
        return json.loads(resp.read().decode("utf-8"))


def download_file(url: str, dest: Path) -> bool:
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=45, context=ctx) as resp:
            data = resp.read()
            dest.write_bytes(data)
            print(f"[OK] Downloaded {dest.name} ({len(data)} bytes) from {url}")
            return True
    except Exception as e:
        print(f"[WARN] Failed download {url}: {e}")
        return False


def main():
    manifest_records = []

    # 1. Fetch Zenodo Record 15579213 (Phishing Detection Behavior, Communication Intensity, Security Stress)
    for rec_id in ["15579213", "17014954"]:
        api_url = f"https://zenodo.org/api/records/{rec_id}"
        try:
            rec = fetch_json(api_url)
            title = rec.get("metadata", {}).get("title", f"Zenodo_{rec_id}")
            doi = rec.get("doi", f"10.5281/zenodo.{rec_id}")
            print(f"\n=== Zenodo Record {rec_id}: {title} (DOI: {doi}) ===")
            for fobj in rec.get("files", []):
                fname = fobj.get("key") or fobj.get("filename")
                furl = fobj.get("links", {}).get("self") or fobj.get("links", {}).get("download") or f"https://zenodo.org/records/{rec_id}/files/{fname}?download=1"
                dest = RAW_DIR / f"zenodo_{rec_id}_{fname}"
                if download_file(furl, dest):
                    manifest_records.append({
                        "source": "Zenodo / Kaggle Mirror",
                        "record_id": rec_id,
                        "doi": doi,
                        "title": title,
                        "filename": dest.name,
                        "url": furl,
                    })
        except Exception as e:
            print(f"[WARN] Zenodo {rec_id} metadata fetch failed: {e}")

    # 2. Fetch Mendeley Data (13-Country Cyber-Security Culture, Indian Financial ISP Compliance SEM, Cybersecurity Awareness)
    for m_id in ["59tp8sdgr8", "c88wycrdzy", "d85b23hvpw", "tb9nnp6c5f"]:
        for ver in [2, 1]:
            m_url = f"https://data.mendeley.com/public-api/datasets/{m_id}/files?folder_id=root&version={ver}"
            try:
                files_list = fetch_json(m_url)
                if isinstance(files_list, list) and len(files_list) > 0:
                    print(f"\n=== Mendeley Dataset {m_id} (v{ver}): {len(files_list)} files ===")
                    for fobj in files_list:
                        fname = fobj.get("filename", f"{m_id}.dat")
                        dl_url = fobj.get("content_details", {}).get("download_url")
                        if dl_url:
                            dest = RAW_DIR / f"mendeley_{m_id}_v{ver}_{fname}"
                            if download_file(dl_url, dest):
                                manifest_records.append({
                                    "source": "Mendeley Data",
                                    "record_id": f"{m_id}.v{ver}",
                                    "doi": f"10.17632/{m_id}.{ver}",
                                    "title": "Working from home during COVID-19 crisis - A Cyber-Security Culture Assessment Survey" if m_id == "59tp8sdgr8" else f"Mendeley_{m_id}",
                                    "filename": dest.name,
                                    "url": dl_url,
                                })
                    break
            except Exception as e:
                print(f"[WARN] Mendeley {m_id} v{ver} failed: {e}")

    # 3. Also query Zenodo Search for additional Information Security Culture / Phishing Survey datasets
    search_url = "https://zenodo.org/api/records?q=%22security+culture%22+OR+%22phishing%22+survey+Likert&type=dataset&size=5"
    try:
        sdata = fetch_json(search_url)
        hits = sdata.get("hits", {}).get("hits", [])
        print(f"\n=== Zenodo Search found {len(hits)} additional dataset records ===")
        for h in hits:
            rid = str(h.get("id"))
            title = h.get("metadata", {}).get("title", "")
            doi = h.get("doi", "")
            for fobj in h.get("files", []):
                fname = fobj.get("key", "")
                if fname.lower().endswith((".csv", ".xlsx", ".xls", ".sav", ".tsv")):
                    furl = fobj.get("links", {}).get("self") or f"https://zenodo.org/records/{rid}/files/{fname}?download=1"
                    dest = RAW_DIR / f"zenodo_{rid}_{fname}"
                    if not dest.exists():
                        if download_file(furl, dest):
                            manifest_records.append({
                                "source": "Zenodo Open Dataset",
                                "record_id": rid,
                                "doi": doi,
                                "title": title,
                                "filename": dest.name,
                                "url": furl,
                            })
    except Exception as e:
        print(f"[WARN] Zenodo search query failed: {e}")

    manifest_path = RAW_DIR / "raw_download_manifest.json"
    manifest_path.write_text(json.dumps(manifest_records, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[DONE] Saved {len(manifest_records)} downloaded files to {RAW_DIR}")


if __name__ == "__main__":
    main()
