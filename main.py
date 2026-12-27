import argparse, json, re
from pathlib import Path
PIN=re.compile(r"^([A-Za-z0-9_.-]+)==([^\s;#]+)$")
def canonical(name): return re.sub(r"[-_.]+","-",name).lower()
def review(lines,advisories):
    known={(canonical(a["package"]),a["version"]):a for a in advisories}
    hits=[]; skipped=[]
    for raw in lines:
        line=raw.split("#",1)[0].strip()
        if not line: continue
        m=PIN.fullmatch(line)
        if not m: skipped.append(line); continue
        key=(canonical(m[1]),m[2])
        if key in known: hits.append({"package":m[1],"version":m[2],"advisory":known[key]["id"]})
    return {"matches":hits,"unparsed":skipped}
def main():
    p=argparse.ArgumentParser(); p.add_argument("requirements",type=Path); p.add_argument("advisories",type=Path); a=p.parse_args()
    print(json.dumps(review(a.requirements.read_text().splitlines(),json.loads(a.advisories.read_text())),indent=2))
if __name__=="__main__": main()
