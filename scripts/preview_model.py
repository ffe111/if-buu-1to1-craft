"""Create a self-contained offline review model; never touches a server/world save."""
import json
import sys
from pathlib import Path

from building import LEVEL, OY

ROOT = Path(__file__).resolve().parents[1]
FUN = ROOT / 'world/datapacks/if_buu_1to1/data/if_buu/function'


def build(name='model-review.html'):
    ops, materials = [], ['air']
    for call in (FUN/'build_all.mcfunction').read_text(encoding='utf8').splitlines():
        if not call.startswith('function if_buu:0') or 'campus_context' in call:
            continue
        for line in (FUN/(call.split(':')[1]+'.mcfunction')).read_text(encoding='utf8').splitlines():
            parts = line.split()
            if not parts or parts[0] not in ('fill', 'setblock'):
                continue
            n = 6 if parts[0]=='fill' else 3
            p = [int(x.removeprefix('~') or '0') for x in parts[1:n+1]]
            if n==3:
                p *= 2
            mat = parts[n+1].split(':',1)[1].split('[')[0].split('{')[0]
            if mat not in materials:
                materials.append(mat)
            mode = parts[n+2] if n==6 and len(parts)>8 else 'replace'
            assert mode in ('replace','hollow','outline','keep')
            ops.append([*p,materials.index(mat),mode])
    data = {'ops':ops,'m':materials,'floors':[[k,v+OY] for k,v in LEVEL.items() if k!='RF']}
    template = Path(__file__).with_name('preview_model.template.html').read_text(encoding='utf8')
    dest = ROOT/'docs'/name
    dest.write_text(template.replace('/*MODEL*/null',json.dumps(data,separators=(',',':'))), encoding='utf8')
    print(f'{dest}: {len(ops)} operations, {len(materials)} materials')

if __name__=='__main__':
    build(*sys.argv[1:2])
