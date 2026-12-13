"""Run from simulations/colloidal-gel. Outputs stay in this directory."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('--all', action='store_true', help='Build the 17-run comparison player')
parser.add_argument('--repacked', action='store_true', help='Read locally regenerated 121-frame tracks')
args = parser.parse_args()
folder = Path('smooth')
source = Path('../../Gel-Slow.html')
edition = 'all' if args.all else 'gallery'
target = Path('Gel-Smooth-All.html' if args.all else 'Gel-Slow.html')
runs = [json.loads(p.read_text()) for p in Path('data').glob('*.json')]
runs.sort(key=lambda t: (t['curve'][-1][0], -t['w'], t['e'], t['seed']))
if not args.all:
    runs = [r for r in runs if r['name']=='0.059_7_42']
assert len(runs)==(17 if args.all else 1)
with target.open('w') as out:
    out.write((folder / (edition+'.html.in')).read_text())
    out.write('<script id="records" type="application/json">'+json.dumps(runs,separators=(',',':'))+'</script>\n')
    for run in runs:
        name = run['name']
        tag = '<script id="xyz-'+name+'" type="application/octet-stream">'
        if args.repacked or args.all:
            track = (folder / (name+'.txt')).read_text()
        else:
            track = source.read_text().split(tag,1)[1].split('</script>',1)[0]
        out.write(tag+track+'</script>\n')
    js = folder / ('viewer.js' if args.all else 'gallery.js')
    out.write('<script>'+js.read_text()+'</script></body></html>')
print(target)
