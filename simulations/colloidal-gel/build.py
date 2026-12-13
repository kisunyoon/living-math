from pathlib import Path
import json,csv,math
runs=[]
for f in Path('data').glob('*.json'):
 t=json.loads(f.read_text())
 t['frames']=f.with_suffix('.b64').read_text()
 assert len(t['frames'])==math.ceil(41*13213*5/3)*4
 runs.append(t)
runs.sort(key=lambda t:(t['curve'][-1][0],-t['w'],t['e'],t['seed']))
with open('summary.csv','w') as fd:
 w=csv.writer(fd)
 w.writerow('run range_over_d width_nm depth_kBT B2star seed sweeps largest largest_pct largest_116 mean_coordination face_count wrap_count first_wrap last31_face last31_wrap last31_xyz final_mask MSD_short MSD_long log_slope'.split())
 for t in runs:
  a=t['curve'];m=t['msd'];end=a[-1]
  w.writerow([t['name'],t['w'],round(1120*t['w'],2),t['e'],round(t['b2'],5),t['seed'],end[0],end[1],round(end[1]/132.13,2),t['end116'],t['z'],sum(r[3]!='-' for r in a),sum(r[2]>0 for r in a),next((r[0] for r in a if r[2]),''),sum(r[3]!='-' for r in a[-31:]),sum(r[2]>0 for r in a[-31:]),sum(r[2]==7 for r in a[-31:]),end[2],round(m[0],5),round(m[-1],5),round(math.log(m[-1]/m[0])/math.log(30),3)])
style=Path('original.html').read_text().split('<style>')[1].split('</style>')[0]
html=Path('lab.html').read_text().replace('__STYLE__',style).replace('__JS__',Path('viewer.js').read_text()).replace('__DATA__',json.dumps(runs,separators=(',',':')))
Path('Gel-60um.html').write_text(html)
