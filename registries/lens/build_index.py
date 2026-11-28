#!/usr/bin/env python3
"""Normalize the selected Lensfun XML source profiles; CC BY-SA 3.0 data."""
from pathlib import Path
import xml.etree.ElementTree as ET
import json, hashlib, sqlite3

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "upstream/lensfun"
def run():
    rows = []
    manifest = json.loads((SOURCE / "manifest.json").read_text())
    for entry in manifest["files"]:
        p = SOURCE / entry["file"]
        raw = p.read_bytes()
        git_hash = hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
        if git_hash != entry["sha"]:
            raise ValueError(f"Source hash mismatch: {p}")
        xml = ET.fromstring(raw)
        lenses = xml.findall("lens")
        if len(lenses) != entry["count"]:
            raise ValueError(f"Profile count mismatch: {p}")
        occurrences = {}
        for lens in lenses:
            maker = lens.findtext("maker")
            model = lens.findtext("model")
            mounts = [n.text for n in lens.findall("mount")]
            identity = json.dumps([p.name,maker,model,mounts,lens.findtext("cropfactor"),lens.findtext("aspect-ratio")],ensure_ascii=False)
            occurrence = occurrences.get(identity,0)
            occurrences[identity] = occurrence+1
            key = hashlib.sha256((identity+":"+str(occurrence)).encode()).hexdigest()[:24]
            rows.append({"id":"lens.lensfun."+key,"maker":maker,"model":model,"model_aliases":[{"name":n.text,"language":n.get("lang")} for n in lens.findall("model") if n.get("lang")],"mounts":mounts,"crop_factor":lens.findtext("cropfactor"),"aspect_ratio":lens.findtext("aspect-ratio"),"projection_type":lens.findtext("type"),"focal_mm": [n.attrib for n in lens.findall("focal")], "aperture_f_number":[n.attrib for n in lens.findall("aperture")],"calibration":[{"kind":n.tag,**n.attrib} for cal in lens.findall("calibration") for n in cal],"source_file":p.name,"source_blob":git_hash,"source_url":entry["source_url"],"license":"CC-BY-SA-3.0","status":"upstream_profile_not_independently_verified","visual_assets":[]})
    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    (out/"lenses.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    db = out/"lenses.sqlite"
    with sqlite3.connect(db) as con:
        con.executescript("DROP TABLE IF EXISTS lenses; DROP TABLE IF EXISTS lens_fts; CREATE TABLE lenses(id TEXT PRIMARY KEY,maker TEXT,model TEXT,record TEXT); CREATE VIRTUAL TABLE lens_fts USING fts5(id UNINDEXED,maker,model,mounts);")
        for r in rows:
            con.execute("INSERT INTO lenses VALUES(?,?,?,?)",(r["id"],r["maker"],r["model"],json.dumps(r,ensure_ascii=False)))
            con.execute("INSERT INTO lens_fts VALUES(?,?,?,?)",(r["id"],r["maker"],r["model"]," ".join(r["mounts"])))
        assert con.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
    print(f"Built {len(rows)} lens profiles; not deduplicated physical models")
if __name__=="__main__":
    run()
