"""Offline first-image check by autonomous AI agents. Run after intake and transform validation."""
import csv, json, sys, subprocess
from pathlib import Path

def inspect(path):
    groups = {}
    with open(path, encoding='utf-8-sig', newline='') as f:
        reader = csv.reader(f, strict=True)
        if next(reader, []) != ['style_id','color','position','url']:
            raise ValueError
        for n, raw in enumerate(reader, 2):
            style, color, pos, url = (v.strip() for v in raw)
            if not style or not color or not url or not pos.isdecimal() or int(pos)<1:
                raise ValueError
            groups.setdefault((style,color.lower()),{}).setdefault(int(pos),[]).append(n)
    if not groups:
        raise ValueError
    return [dict(style=s,color_key=c,position=min(p),records=p[min(p)])
            for (s,c),p in sorted(groups.items()) if len(p[min(p)])>1]

def main():
    if len(sys.argv)!=4:
        return 2
    try:
        issues = inspect(sys.argv[2])
    except (OSError,ValueError,csv.Error):
        print('Cannot assess image priority / Priorité indéterminée')
        return 2
    if issues:
        print(json.dumps(dict(hold=issues),ensure_ascii=False))
        return 3
    verifier = Path(__file__).with_name('verify_example.py')
    if not verifier.is_file():
        print('Verifier unavailable / Vérificateur indisponible')
        return 2
    return subprocess.run([sys.executable,str(verifier),*sys.argv[1:]]).returncode

if __name__=='__main__':
    sys.exit(main())
