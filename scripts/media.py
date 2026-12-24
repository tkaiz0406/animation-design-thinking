"""Offline video inspection. Requires Python 3.9+, ffmpeg and ffprobe."""
import csv,json,sys,subprocess as sp,math,shutil,html
from pathlib import Path
from fractions import Fraction
def run(*args):
    return sp.check_output(list(map(str,args)))
def probe(*args):
    return json.loads(run('ffprobe','-v','error','-of','json',*args,src))
if len(sys.argv)<3: sys.exit('media.py info|check|frames|page VIDEO [options]')
mode=sys.argv[1]
src=Path(sys.argv[2]).resolve(strict=True)
data=probe('-show_streams','-show_format')
v=next((s for s in data['streams'] if s['codec_type']=='video' and not s['disposition']['attached_pic']),None)
if not v:sys.exit('Missing video')
duration=float(v.get('duration') or data['format']['duration'])
fps=float(Fraction(v['avg_frame_rate'] if v['avg_frame_rate']!='0/0' else v['r_frame_rate']))
audio=any(s['codec_type']=='audio' for s in data['streams'])
print(json.dumps(dict(seconds=duration,width=v['width'],height=v['height'],fps=fps,audio=audio)))
def ff(*args):return run('ffmpeg','-nostdin','-v','error','-xerror','-n','-i',src,*args)
if mode=='check':
    ff('-map','0:'+str(v['index']),'-map','0:a?','-f','null','-')
    print('Decode OK')
elif mode=='frames':
    out=Path(sys.argv[3])
    times=list(map(float,sys.argv[4:]))
    if not times or not all(0<=t<duration for t in times):sys.exit('Invalid frame times')
    out.mkdir(parents=True,exist_ok=True)
    for i,t in enumerate(times):
        f=out/f'{i:03}-{t:.4f}.png'
        ff('-ss',t,'-frames:v','1',f)
        if not f.exists():sys.exit('No frame at or after requested time')
elif mode=='page':
    root=Path(__file__).resolve().parents[1]
    rows=list(csv.reader(Path(sys.argv[3]).read_text(encoding='utf-8-sig').splitlines()))
    if len(rows)<2 or rows.pop(0)!=next(csv.reader((root/'templates/segments.csv').read_text(encoding='utf8').splitlines())):sys.exit('Check CSV header or empty table')
    last=0
    for i,row in enumerate(rows,2):
        if len(row)!=8:sys.exit(f'Check columns at {i}')
        a,b=map(float,row[:2])
        if not last<=a<b<=duration+.001:sys.exit(f'Check times at {i}')
        last=b
    pts=[float(f['best_effort_timestamp_time']) for f in probe('-select_streams',str(v['index']),'-show_frames','-show_entries','frame=best_effort_timestamp_time')['frames'] if 'best_effort_timestamp_time' in f]
    if not pts:sys.exit('No frame timestamps')
    pts=[round(t-pts[0],7) for t in pts]
    wave=[]
    if audio:
        raw=ff('-map','0:a:0','-ac','1','-ar','8000','-f','u8','-')
        n=max(1,math.ceil(len(raw)/900))
        wave=[max(max(raw[j:j+n])-128,128-min(raw[j:j+n])) for j in range(0,len(raw),n)]
    out=Path(sys.argv[4])
    out.mkdir(parents=True,exist_ok=False)
    filename='clip'+src.suffix.lower()
    shutil.copyfile(src,out/filename)
    payload=json.dumps([filename,rows,pts,wave],ensure_ascii=False).replace('<',r'\u003c')
    (out/'index.html').write_text((root/'assets/player.html').read_text(encoding='utf8').replace('/*DATA*/',payload),encoding='utf8')
elif mode!='info':sys.exit('Unknown command')
