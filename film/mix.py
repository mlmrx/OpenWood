import numpy as np, soundfile as sf, json, subprocess
from scipy.signal import butter,sosfilt,resample
from dialogue import lines
sr=24000
out=np.zeros(92*sr)
rng=np.random.default_rng(5)
def band(a,l,h):
    return sosfilt(butter(3,[l,h],fs=sr,btype='band',output='sos'),a)
def add(t,a):
    i=int(t*sr)
    out[i:i+len(a)]+=a[:len(out)-i]
def noise(t,d,v,l,h,decay=0):
    x=np.arange(int(d*sr))/sr
    a=band(rng.normal(size=len(x)),l,h)
    add(t,a/a.std()*v*np.exp(-x*decay)*np.minimum(1,(d-x)*6))
noise(0,79,.013,85,440)
noise(0,79,.009,1600,9500)
noise(46,33,.022,150,650)
for t in [.55,6.4,33,55,71]:
    noise(t,4,.095,34,103,1.3)
for t in [8,16,19,19.15,25.5,43,46.6,63.7,79,90.12,91.4]:
    noise(t,.32,.19,150,4800,29)
    noise(t,.55,.17,51,180,12)
for t,d in [(19,1.6),(25.6,6.3),(32,5),(63.7,4),(85.6,4.4)]:
    noise(t,d,.022,1800,8000)
    noise(t,.38,.09,1300,7500,8)
for t in [42,45,73,75.5,78,82.2,84.6,89.4]:
    x=np.arange(20400)/sr
    bell=sum(np.sin(2*np.pi*f*x) for f in [1075,1630,2472,3237])
    add(t,.042*bell*np.exp(-34*(x%.066))*np.minimum(1,(.85-x)*9))
cues=[]
for i,(t,who,line) in enumerate(lines):
    a,r=sf.read(f'work/v{i}.wav')
    gap=(lines[i+1][0] if i+1<len(lines) else 91.7)-t-.12
    if len(a)>gap*r:
        adjusted=subprocess.check_output(['ffmpeg','-loglevel','error','-i',f'work/v{i}.wav','-af',f'atempo={len(a)/(gap*r):.5f}','-ar',str(sr),'-f','f32le','-'])
        a=np.frombuffer(adjusted,dtype='<f4')[:int(gap*sr)]
    elif r!=sr:
        a=resample(a,round(len(a)*sr/r))
    if who!='Mara':
        a=band(a,300 if who=='Radio' else 410,3500 if who=='Radio' else 2600)
        a=np.tanh(a*6)
        add(t+.084,a*.06)
    a=np.tanh(a*.143/(a.std()+1e-6))
    add(t,a)
    cues.append([t,t+len(a)/sr,who+': '+line])
sf.write('work/mix.wav',np.tanh(out*1.45),sr)
with open('lib/pilot-cues.json','w') as f:json.dump(cues,f,indent=2,ensure_ascii=True)
