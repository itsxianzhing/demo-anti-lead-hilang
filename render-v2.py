#!/usr/bin/env python3
"""Render demo v2 Versi A 35s 1080x1920, gerakan sungguhan frame-by-frame."""
import math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W,H,FPS,DUR=1080,1920,30,35
CREAM=(247,242,233); INK=(24,22,18); ORANGE=(232,116,32); LIME=(168,204,54)
WHITE=(255,255,255); GREY=(110,104,94); CARD=(255,253,248); WA=(236,229,221); GREEN=(37,211,102)
FB='/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'; FR='/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
def f(sz,bold=True): return ImageFont.truetype(FB if bold else FR,sz)
def clamp(x,a=0,b=1): return max(a,min(b,x))
def ease(x): x=clamp(x); return 1-(1-x)**3
def lerp(a,b,t): return a+(b-a)*t

def wrap(d,text,font,maxw):
    words,lines,cur=text.split(),[],''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines

def text(d,xy,s,font,fill=INK,anchor='la',spacing=8,maxw=None,align='left'):
    x,y=xy
    if maxw:
        for ln in wrap(d,s,font,maxw):
            w=d.textlength(ln,font=font)
            xx=x if align=='left' else x+(maxw-w)/2 if align=='center' else x+maxw-w
            d.text((xx,y),ln,font=font,fill=fill); y+=font.size+spacing
        return y
    d.text((x,y),s,font=font,fill=fill,anchor=anchor); return y+font.size

def rr(d,box,r,fill,outline=None,width=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)

def overlay(d,s,sub=None):
    rr(d,(48,56,W-48,330),36,INK)
    text(d,(84,86),s,f(56),WHITE,maxw=W-168,spacing=6)
    if sub: text(d,(84,250),sub,f(34,False),(255,205,150),maxw=W-168)

def dummy(d,big=False):
    if big:
        rr(d,(240,1560,W-240,1660),50,ORANGE)
        text(d,(W//2,1610),'DEMO · DATA DUMMY',f(44),WHITE,anchor='mm')
    else:
        rr(d,(48,H-108,470,H-44),32,(24,22,18))
        text(d,(76,H-92),'DEMO · DATA DUMMY',f(30),WHITE)
        text(d,(W-48,H-92),'@itsxianzhing',f(30),GREY,anchor='ra')

def cursor(d,x,y,click=0):
    if click>0:
        r=int(18+40*click); d.ellipse((x-r,y-r,x+r,y+r),outline=ORANGE,width=6)
    d.polygon([(x,y),(x,y+58),(x+16,y+44),(x+26,y+72),(x+40,y+64),(x+30,y+38),(x+52,y+38)],fill=INK,outline=WHITE)

def bubble(d,x,y,w,s,side='left',time='',alpha=1):
    font=f(38,False); lines=wrap(d,s,font,w-56); h=len(lines)*50+64
    fill=WHITE if side=='left' else (217,253,211)
    rr(d,(x,y,x+w,y+h),28,fill)
    yy=y+24
    for ln in lines: d.text((x+28,yy),ln,font=font,fill=INK); yy+=50
    if time: d.text((x+w-28,y+h-42),time,font=f(26,False),fill=GREY,anchor='ra')
    return h

def scene_before(d,t):
    # t 0-3 : WA mock, zoom feel via scaling chat block upward
    d.rectangle((0,0,W,H),fill=WA)
    overlay(d,'Chat diam setelah dikasih harga. Terus tenggelam.')
    z=ease(t/3); y0=int(lerp(430,390,z))
    rr(d,(48,y0,W-48,y0+1180),40,(245,240,232))
    text(d,(92,y0+36),'Customer dummy — custom kaos',f(36),INK)
    text(d,(92,y0+88),'online terakhir kemarin',f(30,False),GREY)
    bubble(d,92,y0+170,760,'Kak, harga 50 kaos custom berapa? Buat minggu depan.','left','21.04')
    if t>0.7: bubble(d,228,y0+430,760,'50 pcs mulai Rp65rb/pcs kak, desain bisa dibantu. DP 50% buat kunci slot ya.','right','21.07')
    if t>1.5:
        # typing dots then vanish
        ph=(t*2)%1
        for i in range(3):
            r=12 if ph*3>i else 7
            d.ellipse((120+i*44-r,y0+730-r,120+i*44+r,y0+730+r),fill=GREY)
        text(d,(92,y0+790),'…tidak ada balasan',f(36,False),GREY)
    if t>2.1:
        rr(d,(292,y0+900,W-292,y0+985),42,(220,212,198))
        text(d,(W//2,y0+942),'BESOK PAGI · CHAT TENGGELAM',f(32),INK,anchor='mm')
    dummy(d)

def panel(d,title):
    d.rectangle((0,0,W,H),fill=CREAM)
    rr(d,(48,380,W-48,1680),44,CARD,outline=(232,224,208),width=3)
    text(d,(92,424),title,f(40),INK)
    rr(d,(92,486,300,494),4,ORANGE)

def scene_extract(d,t): # 3-6 local 0-3
    panel(d,'Catatan lead — otomatis terisi')
    overlay(d,'Di demo yang lagi gw bangun, chatnya dicatat sendiri.')
    fields=[('Produk','Kaos custom'),('Qty','50 pcs'),('Desain','Dibantu, belum final'),('Deadline','Minggu depan'),('Harga','Rp65rb/pcs'),('DP','50% · belum masuk')]
    for i,(k,v) in enumerate(fields):
        p=ease((t-0.25*i)/0.45)
        if p<=0: continue
        y=560+i*168; x=int(lerp(160,92,p))
        rr(d,(x,y,W-92,y+132),28,WHITE,outline=(235,228,212),width=2)
        text(d,(x+36,y+22),k.upper(),f(28),GREY)
        text(d,(x+36,y+62),v,f(42),INK)
        cx,cy=W-170,y+66
        d.ellipse((cx-34,cy-34,cx+34,cy+34),fill=LIME)
        d.line([(cx-16,cy),(cx-4,cy+14),(cx+20,cy-16)],fill=INK,width=8)
    dummy(d)

def scene_score(d,t): # 6-12 local 0-6
    panel(d,'Skor keseriusan lead')
    overlay(d,'Dinilai keseriusannya. Ada alasannya, bukan sulap.')
    p=ease(t/2.2); score=int(round(67*p))
    text(d,(W//2,760),str(score),f(300),INK,anchor='mm')
    text(d,(W//2,940),'/ 100',f(44,False),GREY,anchor='mm')
    rr(d,(140,1030,W-140,1086),28,(235,228,212))
    rr(d,(140,1030,140+int((W-280)*0.67*p),1086),28,ORANGE)
    reasons=['Qty & deadline jelas  +','Tanya harga spesifik  +','Diam setelah harga  −','DP belum masuk  −']
    for i,r in enumerate(reasons):
        if t>1.6+0.55*i:
            y=1160+i*92
            text(d,(140,y),('+ ' if r.endswith('+') else '- ')+r[:-2],f(38,False),INK)
    if t>4.2:
        rr(d,(240,1540,W-240,1640),50,(255,238,220),outline=ORANGE,width=4)
        text(d,(W//2,1590),'STATUS: MENUNGGU FOLLOW-UP',f(36),ORANGE,anchor='mm')
    dummy(d)

def scene_follow(d,t): # 12-19 local 0-7
    panel(d,'Draft follow-up H+1')
    overlay(d,'Follow-up besoknya disiapkan. Yang kirim tetap manusia.')
    # button + cursor
    rr(d,(92,560,W-92,700),36,INK)
    text(d,(W//2,630),'Buat follow-up H+1',f(44),WHITE,anchor='mm')
    if t<1.4:
        p=ease(t/1.4); cursor(d,lerp(820,540,p),lerp(1050,640,p),click=clamp((t-1.15)/0.25) if t>1.15 else 0)
    msg='Halo kak, izin follow-up soal 50 kaos custom buat minggu depan. Slot produksinya masih bisa kami kunci hari ini kalau DP-nya masuk. Mau lanjut, atau ada yang mau diubah dulu?'
    if t>=1.4:
        words=msg.split(); n=int(clamp((t-1.4)/3.2)*len(words))
        rr(d,(92,760,W-92,1330),32,WHITE,outline=(235,228,212),width=2)
        text(d,(132,800),' '.join(words[:n])+(' |' if n<len(words) else ''),f(42,False),INK,maxw=W-264,spacing=12)
    if t>5.0:
        pulse=0.5+0.5*math.sin((t-5)*6)
        rr(d,(92,1400,W-92,1540),36,LIME)
        text(d,(W//2,1470),'Periksa dulu, baru kirim',f(44),INK,anchor='mm')
        if pulse>0.7: rr(d,(92,1400,W-92,1540),36,None,outline=ORANGE,width=6)
    dummy(d)

def scene_owner(d,t): # 19-26 local 0-7
    panel(d,'Ringkasan owner — hari ini')
    overlay(d,'Owner tinggal lihat: siapa dihubungi hari ini.')
    cards=[('Lead',3),('Siap DP',1),('Follow-up',1)]
    for i,(k,v) in enumerate(cards):
        x=92+i*300
        rr(d,(x,560,x+272,800),32,WHITE,outline=(235,228,212),width=2)
        text(d,(x+136,660),str(int(round(v*ease(t/1.2)))),f(96),INK,anchor='mm')
        text(d,(x+136,724),k,f(27,False),GREY,anchor='mm',maxw=240,align='center')
    rows=[('Serius, mau DP','88','SIAP DP',LIME),('Diam setelah harga','67','FOLLOW-UP HARI INI',ORANGE),('Cuma nanya harga','34','NANYA',GREY)]
    # middle row rises
    rise=ease((t-2.2)/1.4)
    order=[(rows[0],0),(rows[1],1-rise*0.35),(rows[2],2)]
    for (name,score,st,col),pos in order:
        y=int(900+pos*210)
        hl = st=='FOLLOW-UP HARI INI'
        rr(d,(92,y,W-92,y+170),32,(255,238,220) if hl else WHITE,outline=ORANGE if hl else (235,228,212),width=4 if hl else 2)
        text(d,(132,y+34),name,f(42),INK)
        text(d,(132,y+96),st,f(30),col)
        text(d,(W-140,y+85),score,f(64),INK,anchor='mm')
    dummy(d)

def scene_dp(d,t): # 26-31 local 0-5
    panel(d,'Lead serius — 100 kaos komunitas')
    overlay(d,'Yang siap DP naik ke permukaan.')
    text(d,(92,580),'Skor 88 · desain final · deadline jelas',f(38,False),GREY)
    rr(d,(92,700,W-92,850),36,INK)
    text(d,(W//2,775),'Tandai DP masuk',f(46),WHITE,anchor='mm')
    if t<1.5:
        p=ease(t/1.5); cursor(d,lerp(840,540,p),lerp(1150,785,p),click=clamp((t-1.25)/0.25) if t>1.25 else 0)
    if t>=1.5:
        p=ease((t-1.5)/0.8)
        rr(d,(92,940,W-92,1240),36,(240,248,220),outline=LIME,width=4)
        text(d,(W//2,1030),'DP MASUK',f(72),INK,anchor='mm')
        text(d,(W//2,1130),'Status: LUNAS · slot terkunci',f(40,False),INK,anchor='mm')
        # stamp scale-in
        s=lerp(1.6,1.0,p)
        d.ellipse((W//2-90*s,1320-90*s,W//2+90*s,1320+90*s),outline=ORANGE,width=8)
        text(d,(W//2,1320),'100',f(64),ORANGE,anchor='mm')
    dummy(d)

def scene_close(d,t): # 31-35
    d.rectangle((0,0,W,H),fill=CREAM)
    text(d,(W//2,520),'Anti-Lead-Hilang',f(84),INK,anchor='mm')
    text(d,(W//2,640),'chat dicatat · keseriusan dinilai',f(42,False),GREY,anchor='mm')
    text(d,(W//2,710),'follow-up disiapkan · manusia yang kirim',f(42,False),GREY,anchor='mm')
    overlay(d,'Masih demo dummy. Lagi gw bangun buat bisnis custom.')
    dummy(d,big=True)
    if t>1.2:
        rr(d,(140,1720,W-140,1840),60,INK)
        text(d,(W//2,1780),'Diskusi workflow di komen ya',f(36),WHITE,anchor='mm')

def frame(t):
    im=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(im)
    if t<3: scene_before(d,t)
    elif t<6: scene_extract(d,t-3)
    elif t<12: scene_score(d,t-6)
    elif t<19: scene_follow(d,t-12)
    elif t<26: scene_owner(d,t-19)
    elif t<31: scene_dp(d,t-26)
    else: scene_close(d,t-31)
    return im

if __name__=='__main__':
    out=sys.argv[1]
    cmd=['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
         '-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','medium','-movflags','+faststart',out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
    for i in range(FPS*DUR):
        p.stdin.write(frame(i/FPS).tobytes())
        if i%150==0: print(i,flush=True)
    p.stdin.close(); p.wait(); print('exit',p.returncode)
