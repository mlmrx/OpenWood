import cv2 as c,numpy as n,math,subprocess,json,sys
from math import sin,cos,pi
W,H=540,960
fps=24
rng=n.random.default_rng(22)
rain=rng.uniform(size=(350,3))
noise=rng.integers(-7,8,(H,W),dtype=n.int16)
ink='090f1b'; dark='101e2d'; blue='23485f'; sky='568b9b'; mist='abceca'; red='fa392b'; peach='ffc39a';rust='c74731'; skin='ed8759';paper='fff3d2'
def col(s):return tuple(bytes.fromhex(s)[::-1])
def pt(x,y):return round(x),round(y)
def line(x,y,u,v,s,w=2):c.line(im,pt(x,y),pt(u,v),col(s),w,c.LINE_AA)
def poly(s,*points):c.fillPoly(im,[n.rint(n.array(points).reshape(-1,2)).astype('int32')],col(s),c.LINE_AA)
def oval(x,y,w,h,s,r=0):c.ellipse(im,pt(x,y),pt(max(w,1),max(h,1)),r,0,360,col(s),-1,c.LINE_AA)
def box(x,y,w,h,s):c.rectangle(im,pt(x,y),pt(x+w,y+h),col(s),-1)
def txt(x,y,s,k=1,color=paper):c.putText(im,s,pt(x,y),c.FONT_HERSHEY_DUPLEX,k,col(color),max(1,int(2*k)),c.LINE_AA)
def glow(x,y,r,s=red):
    for j in range(4,0,-1):
        q=r*j
        a,b=pt(x-q,y-q);d,e=pt(x+q,y+q)
        if d<=0 or e<=0:continue
        crop=im[max(b,0):e,max(a,0):d]
        if not crop.size:continue
        layer=crop.copy()
        c.circle(layer,pt(x-max(a,0),y-max(b,0)),int(q),col(s),-1,c.LINE_AA)
        c.addWeighted(layer,.18,crop,.82,0,crop)
    oval(x,y,r*.48,r*.48,paper)
def storm():
    for a,b,f in rain:
        y=(b*1100+t*(700+f*1350))%1100-70
        x=(a*700-y*.32)%700-70
        line(x,y,x-4-11*f,y+14+35*f,blue if f<.88 else sky,1)
def city():
    im[:]=col(blue)
    oval(360,220,125,125,sky)
    for j in range(3):
        for i in range(24):
            x=(i*46-t*10*(j+1))%1060-120
            y=290+j*95+60*sin(i*71+j)
            box(x,y,46,700,[dark,blue,ink][j])
            for a in range(4):box(x+8,y+15+a*23,6,10,peach if (i+a)%5==0 else sky)
def tower():
    city()
    box(0,550,540,450,blue)
    for j in range(85):
        y=550+j*5
        x=(j*73-t*(15+j))%730-100
        line(x,y,x+j+12,y-3,sky if j%4 else dark,2+j//20)
    poly(ink,0,490,304,491,346,573,410,633,521,713,540,960,0,960)
    box(10,390,271,126,dark);box(0,380,300,15,ink)
    for i in range(6):box(23+i*43,420,34,51,peach if i<4 else blue)
    for i in range(10):
        y=112+i*27
        for d in [-1,1]:
            line(210,y,210+d*(i+1)*5,y+27,ink,3)
            line(210+d*i*5,y,210+d*(i+1)*5,y+27,ink,5)
            line(210,190,210+d*176,404,ink,2)
    glow(210,110,6+12*(.5+.5*cos(t*4)))
    if t<6:txt(42,759,'PORT CALE',1.26);txt(44,797,'23 : 47    /    CHANNEL 3',.6,mist)
def bridge():
    city()
    poly(dark,245,432,295,432,800,960,-260,960)
    for j in range(11):
        z=(j-t*3)%11
        k=1/(.45+z)
        for d in [-1,1]:
            x=270+d*300*k
            line(x,432+236*k,x,432-520*k,ink,max(1,int(21*k)))
            line(x,432-520*k,x,432-920*k,ink,max(2,int(35*k)))
            line(x,432-400*k,270,432-400*k,ink,max(1,int(30*k)))
            line(270+d*95*k,432+245*k,270+d*78*k,432+200*k,mist,max(1,int(7*k)))
            if k>.2:glow(x,432-410*k,6*k)
    for d in [-1,1]:
        line(270,430,270+d*440,720,ink,11)
        line(270,430,270+d*440,680,mist,2)
    for j in range(4):
        k=1/((j-t*.86)%4+.18)
        x=270-100*k;y=435+145*k
        box(x-40*k,y-25*k,80*k,30*k,ink)
        for d in [-1,1]:glow(x+d*28*k,y,10*k,paper)
    x=352+30*sin(t*1.6);y=642+24*sin(t*2)
    poly(ink,x-114,y,x-76,y-76,x+68,y-76,x+114,y,x+114,y+89,x-114,y+89)
    poly(blue,x-89,y-9,x-63,y-67,x+57,y-67,x+88,y-9)
    for d in [-1,1]:
        box(x+d*84-25,y+22,50,17,red);glow(x+d*84,y+30,14+9*sin(t*3))
        line(x+d*84,y+96,x+d*97,943,rust,5)
def panel():
    im[:]=col(dark)
    box(23,156,494,309,ink)
    for x in range(40,510,23):line(x,180,x,442,dark,1)
    for y in range(180,450,23):line(38,y,500,y,dark,1)
    txt(54,218,'WPC     /     EMERGENCY' if t>25 else 'WPC     /     STUDIO B',.77,mist)
    txt(70,411,'23:59:00' if t>25 else '23:47:%02d'%int(t),2.48,red if t>25 else paper)
    last=290
    for x in range(40,500,2):
        y=290+(5+amp*65)*sin(x*.21+t*17)*sin(.041*x+t*5)
        line(x-2,last,x,y,red if t>19 else mist,2);last=y
    for i in range(5):
        x=60+i*104
        box(x-34,520,72,79,ink)
        box(x-27,527,54,60,red if i==2 and t>=19 else blue)
        txt(x-12,571,str(i+1),1.1)
        if i==2 and t>=19:glow(x,541,11+amp*7)
        box(x-7,646,14,250,ink)
        box(x-34,705+i*22,68,47,sky)
        box(x-34,726+i*22,68,5,ink)
    if 12<t<15:
        x=100+165*min(1,(t-12)/2);y=1120-404*min(1,t-12)
        line(x,y+330,x,y,skin,80);oval(x,y,29,43,peach)

def face(m):
    city()
    storm()
    for x in [35,442]:box(x,0,16,960,ink)
    box(0,629,540,331,ink)
    x=248+19*sin(t*1.7)+8*sin(t*4)
    y=397+10*cos(t*2.8)+7*amp
    if not m:x+=32
    hair=ink
    coat=rust if m else blue
    oval(x-31,y-25,169,222,hair)
    if m:poly(ink,x-198,y-25,x-234+12*sin(t*4),y+271,x+117,y+212,x+101,y-10)
    poly(rust,x-88,y+59,x+34,y+116,x+53,720,x-130,714)
    poly(coat,x-112,y+168,x-302,730,0,960,540,960,x+164,690,x+38,y+202,x-23,709)
    poly(ink,x-112,y+168,x-136,677,x+19,881,x-21,707)
    line(x-122,624,x-170,669,skin,7)
    line(x-166,670,x-80,812,skin,4)
    poly(skin,x-124,y-117,x+89,y-167,x+131,y-83,x+130,y+28,x+107,y+135,x+62,y+175+amp*8,x-25,y+146,x-124,y+40)
    poly(peach,x+25,y-123,x+96,y-147,x+121,y-36,x+111,y+50,x+70,y+57,x+41,y+10)
    poly(rust,x+46,y-16,x+40,y+62,x+90,y+53,x+65,y+35)
    poly(ink,x-162,y-10,x-116,y-154,x+51,y-196,x+104,y-159,x+33,y-98,x-91,y-61,x-123,y+135)
    for i in range(7):
        line(x-155+i*10,y-85,x-120+i*3+8*sin(t*4+i),y+136-i*12, dark,4)
    blink=min(1,abs((t+.6*m)%3.13-1.4)*10)
    gaze=8*sin(t*.91)+6*sin(int(t*1.6))
    for i in [-1,1]:
        u=x+33+i*59
        v=y-14+i*4
        w=31-i*5
        h=(13+4*sin(t*1.3))*blink
        oval(u,v,w,h,paper)
        oval(u+gaze,v,12,h,ink)
        if h>6:oval(u+gaze+3,v-5,3,3,paper)
        line(u-w,v-4,u-3,v-h-2,ink,6)
        line(u-3,v-h-2,u+w,v-4,ink,5)
        line(u-w,v-30-i*6,u+w,v-35+i*6+amp*9,ink,10)
    a=amp if speaking==('Mara' if m else 'Elias') else 0
    oval(x+47,y+90,34-11*a,3+16*a,ink,-4)
    if a>.35:line(x+28,y+86,x+64,y+84,paper,3)
    if m:
        oval(x-133,y-4,51,86,blue);oval(x-130,y,44,78,ink);oval(x-129,y,29,53,dark)
        line(x-141,y-50,x-145,y+42,red,4)
    if t>41 or not m:
        k=max(0,1-(t-41)/1.5)
        u=x-99+38*k;v=y+44+590*k
        line(u,v-51,u-10,v+171,ink,55)
        line(u-20,v-51,u-30,v+171,sky,6)
        line(u-14,v+89,u-122,1040,coat,80)
        oval(u-30,v+76,47,72,skin)
        for i in range(4):line(u-48,v+25+i*23,u+13-i*3,v+40+i*23,peach,17)
    if m and t<41:
        box(411,560,16,410,sky)
        oval(420,503,65,113,ink)
        for j in range(11):line(379,424+15*j,454,424+15*j,blue,6)
    if not m:
        poly(rust,x-24,y+107,x+104,y+118,x+50,y+177)
        for h in range(8):line(x+h*11,y+130,x+h*11-2,y+138,dark,2)
        im[:]=im[:,::-1].copy()
    if t>=79:im[:]=c.convertScaleAbs(im,alpha=.35)
def phone():
    city()
    box(139,209,262,800,ink);box(150,221,240,735,rust)
    box(168,254,204,435,ink)
    txt(165,746,'SOS',2.9)
    glow(271,193,20+11*sin(t*19))
    k=max(0,min(1,(t-89.36)*1.46))
    x=266+220*k+3*sin(t*57);y=465-300*k
    line(x,y-136,x,y+142,sky,60)
    for d in [-1,1]:oval(x+21,y+d*135,64,47,mist)
    if t>88:
        u=700-min(1,(t-88)*.74)*440+k*218
        line(u,y,622,820,blue,89)
        oval(u+22,y,65,88,skin)
        for i in range(4):line(u-34,y-55+i*33,u+33,y-48+i*33,peach,23)
    storm()
def render(i):
    global im,t,amp,speaking
    t=i/fps
    im=n.empty((H,W,3),n.uint8)
    speaking=next((s.split(':')[0] for l,r,s in cues if l<=t<r),'')
    amp=min(1,float(env[i])*4) if speaking else 0
    end,shot=next(p for p in cuts if t<p[0])
    if shot=='sea':tower();storm()
    elif shot=='road':bridge();storm()
    elif shot=='sos':phone()
    elif shot=='mix':panel()
    elif shot=='end':
        im[:]=col(ink)
        txt(44,488,'DEAD AIR',3,red)
        txt(51,540,'11:59   /   OPENWOOD',.8)
    else:face(shot=='m')
    if i==234:c.imwrite('public/pilot-cover.webp',im)
    if shot!='end':
        scale=1.06+.05*sin(t*.92)+(.34 if t>67 and shot=='m' else 0)
        im=c.warpAffine(im,c.getRotationMatrix2D((270,390),1.7*sin(t),scale),(W,H))
        flash=sum(max(0,1-9*abs(t-a)) for a in [.45,.65,6,33,55,71,79])
        if flash:im=c.convertScaleAbs(im,beta=flash*175)
    im=c.add(im,c.merge([n.roll(noise,i*37,0).astype(n.int16)]*3),dtype=c.CV_8U)
    return im
cuts=[(4,'sea'),(8,'road'),(12,'m'),(15,'mix'),(19,'m'),(21,'mix'),(25,'m'),(30,'mix'),(34,'road'),(37,'sos'),(39,'m'),(41,'mix'),(45,'m'),(47,'road'),(50,'e'),(52.5,'m'),(56,'e'),(59,'m'),(61,'road'),(64,'sos'),(68,'mix'),(71,'e'),(73,'m'),(76,'sos'),(79,'m'),(81,'sea'),(83,'m'),(86,'sos'),(88,'m'),(90.25,'sos'),(92,'end')]
import soundfile as sf
wav,_=sf.read('work/mix.wav',dtype='float32')
env=n.sqrt(n.mean(wav.reshape(-1,1000)**2,axis=1))
cues=json.load(open('lib/pilot-cues.json'))
c.setNumThreads(2)
with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','540x960','-r','24','-i','-','-i','work/mix.wav','-c:v','libx264','-preset','veryfast','-crf','18','-maxrate','1750k','-bufsize','3000k','-pix_fmt','yuv420p','-c:a','aac','-b:a','112k','-movflags','+faststart','public/dead-air.mp4'],stdin=subprocess.PIPE) as p:
    for i in range(92*fps):p.stdin.write(render(i).tobytes())
    p.stdin.close()
    assert p.wait()==0
