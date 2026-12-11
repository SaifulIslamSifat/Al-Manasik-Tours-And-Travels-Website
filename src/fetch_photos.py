"""Downloads the free photos into site/assets/img, records credits and rebuilds. Run: python3 src/fetch_photos.py"""
import os, re, json, time, subprocess, sys, urllib.parse, urllib.request
from photos import PHOTOS
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "site", "assets", "img")
CRED = os.path.join(HERE, "credits.json")
UA = {"User-Agent": "AlManasikSiteBuild/1.0 (al-manasiktours@gmail.com)"}
def get(url): return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
credits = json.load(open(CRED, encoding="utf-8")) if os.path.exists(CRED) else {}
os.makedirs(IMG, exist_ok=True)
failed = []
for slot, names in PHOTOS.items():
    if any(os.path.exists(os.path.join(IMG, f"{slot}.{e}")) for e in ("jpg", "jpeg", "png", "webp")):
        continue  # never overwrite a photo already there
    for name in names:
        try:
            q = urllib.parse.urlencode({"action": "query", "format": "json", "titles": "File:" + name,
                "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 1920 if slot == "hero" else 960})
            info = next(iter(json.loads(get("https://commons.wikimedia.org/w/api.php?" + q))["query"]["pages"].values()))["imageinfo"][0]
            data = get(info["thumburl"])
            open(os.path.join(IMG, slot + ".jpg"), "wb").write(data)
            m = info["extmetadata"]
            clean = lambda k: re.sub("<[^>]+>", "", m.get(k, {}).get("value", "")).strip()
            credits[slot] = {"file": name, "author": clean("Artist"), "license": clean("LicenseShortName"), "page": info["descriptionurl"]}
            print("saved", slot, "<-", name); break
        except Exception as e:
            print("  could not get", name, "-", type(e).__name__)
        finally:
            time.sleep(1)
    else:
        failed.append(slot)
json.dump(credits, open(CRED, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
subprocess.run([sys.executable, os.path.join(HERE, "build.py")], check=True)
print("Still missing:", ", ".join(failed) or "none")
