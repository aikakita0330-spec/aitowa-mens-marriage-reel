import os, sys, math, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'work','pydeps'))
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

W,H,FPS,N=1080,1920,30,870
IVORY=(251,247,239); NAVY=(18,38,64); PINK=(217,147,157); PALE=(245,221,224); WHITE=(255,255,255); GRAY=(102,112,123); GREEN=(91,138,120)
FONT='/System/Library/Fonts/Hiragino Sans GB.ttc'
asset=Image.open('public/characters_photo.png').convert('RGBA')
os.makedirs('outputs',exist_ok=True); os.makedirs('work/frames',exist_ok=True)
def font(n,b=False): return ImageFont.truetype(FONT,n,index=0)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def fade(local,a,d=10): return ease((local-a)/d)
def text_center(im,txt,y,size,color=NAVY,spacing=16,stroke=0):
 d=ImageDraw.Draw(im); f=font(size,True); box=d.multiline_textbbox((0,0),txt,font=f,spacing=spacing,align='center',stroke_width=stroke); x=(W-(box[2]-box[0]))//2
 d.multiline_text((x,y),txt,font=f,fill=color,spacing=spacing,align='center',stroke_width=stroke,stroke_fill=WHITE)
 return box[3]-box[1]
def rr(d,box,r,fill,outline=None,w=1): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=w)
def alpha_layer(im,op):
 if op>=.999:return im
 a=im.getchannel('A').point(lambda x:int(x*max(0,op))); im.putalpha(a); return im
def sprite(base,idx,box,op=1):
 # six source regions tuned to generated 3x2 sheet
 regs=[(0,0,550,500),(580,0,1060,500),(1080,0,1664,500),(0,520,490,936),(535,525,1190,936),(1230,525,1664,936)]
 cr=asset.crop(regs[idx]); cr.thumbnail((box[2]-box[0],box[3]-box[1]),Image.Resampling.LANCZOS)
 cr=alpha_layer(cr,op); base.alpha_composite(cr,(box[0]+((box[2]-box[0])-cr.width)//2,box[1]+((box[3]-box[1])-cr.height)//2))
def badge(d,num,title):
 d.ellipse((70,105,150,185),fill=PINK); d.text((110,145),num,font=font(29,True),fill=WHITE,anchor='mm'); d.text((175,145),title,font=font(45,True),fill=NAVY,anchor='lm'); d.line((175,194,860,194),fill=PINK,width=6)
def chip(d,x,y,txt,good=False):
 f=font(29,True); b=d.textbbox((0,0),txt,font=f); width=b[2]+70
 rr(d,(x,y,x+width,y+68),34,WHITE,GREEN if good else (220,216,210),3)
 if good:
  d.ellipse((x+18,y+20,x+46,y+48),outline=GREEN,width=3); d.line((x+25,y+35,x+31,y+41,x+42,y+26),fill=GREEN,width=3)
 d.text((x+(55 if good else 28),y+34),txt,font=f,fill=GREEN if good else NAVY,anchor='lm'); return width
def underline(d,y,width=560): d.line(((W-width)//2,y,(W+width)//2,y-7),fill=PINK,width=14)
def base():
 im=Image.new('RGBA',(W,H),IVORY+(255,)); d=ImageDraw.Draw(im); d.ellipse((720,-270,1320,330),fill=PALE); d.rectangle((0,0,W,18),fill=NAVY); return im,d
def render(f):
 im,d=base(); d.rectangle((70,1835,1010,1840),fill=(230,221,215)); d.rectangle((70,1835,70+int(940*f/(N-1)),1840),fill=PINK)
 if f<90:
  q=f; rr(d,(70,110,285,172),31,NAVY); d.text((177,141),'婚活男性へ',font=font(28,True),fill=WHITE,anchor='mm')
  d.multiline_text((70,245),'条件は悪くないのに\nなぜか交際が続かない\n男性へ。',font=font(64,True),fill=NAVY,spacing=24)
  underline(d,545,610)
  if q>15:
   d.multiline_text((70,650),'女性、実は\nここ見てます',font=font(78,True),fill=NAVY,spacing=10)
   d.ellipse((610,760,665,800),outline=NAVY,width=6); d.ellipse((680,760,735,800),outline=NAVY,width=6); d.ellipse((633,775,643,785),fill=NAVY); d.ellipse((703,775,713,785),fill=NAVY)
  if q>45: rr(d,(70,970,850,1110),20,WHITE); d.multiline_text((105,995),'女性婚活カウンセラーが教える\n結婚相手として見られるポイント5選',font=font(28,True),fill=NAVY,spacing=10)
  sprite(im,5,(550,1130,1050,1815),fade(q,35))
 elif f<210:
  q=f-90; badge(d,'01','店員さんへの態度'); sprite(im,0,(565,520,1040,1010),fade(q,0))
  d.text((70,260),'「私には優しい。」',font=font(49,True),fill=NAVY)
  if q>32:d.multiline_text((70,430),'でも、\n店員さんには…？',font=font(43,True),fill=PINK,spacing=12)
  if q>72: rr(d,(70,1040,1010,1255),24,WHITE); d.multiline_text((110,1075),'自分以外の人への態度も\n意外と見られてます',font=font(46,True),fill=NAVY,spacing=18); underline(d,1250,560)
 elif f<330:
  q=f-210; badge(d,'02','予定が変わった時'); x=70
  for i,t in enumerate(['お店が満席','電車が遅れる','急に雨']):
   if q>i*13: x+=chip(d,x,230,t)+10
  sprite(im,1,(520,330,1030,940),1)
  if q>43:d.multiline_text((70,500),'こんな時の対応、\n結構その人らしさが出る。',font=font(42,True),fill=NAVY,spacing=15)
  if q>66: rr(d,(70,900,560,990),18,(235,235,235)); d.text((315,945),'イライラする？',font=font(34,True),fill=GRAY,anchor='mm')
  if q>81: rr(d,(70,1025,730,1175),20,NAVY); d.multiline_text((105,1045),'GOOD  じゃあどうしよう！\n          って動ける',font=font(34,True),fill=WHITE,spacing=8)
 elif f<450:
  q=f-330; badge(d,'03','意見が違った時'); sprite(im,2,(340,245,1040,790),1)
  if q>2: rr(d,(70,260,510,345),22,PALE); d.text((290,302),'私は〇〇がいいな',font=font(31,True),fill=NAVY,anchor='mm')
  if 22<q<72: rr(d,(520,410,1010,505),22,(232,232,232)); d.text((765,458),'× いや、それは違うでしょ',font=font(29,True),fill=GRAY,anchor='mm')
  if q>57: rr(d,(70,600,760,750),22,NAVY); d.multiline_text((105,620),'そうなんだ！\n俺はこう思うけど、どうする？',font=font(31,True),fill=WHITE,spacing=8)
  if q>85:text_center(im,'意見が同じかより\n“話し合えるか”',1010,53); underline(d,1185,520)
 elif f<570:
  q=f-450; badge(d,'04','小さい約束を守る'); x=70
  for i,t in enumerate(['時間','連絡','言ったこと']):
   if q>i*13:x+=chip(d,x,235,t,True)+14
  sprite(im,3,(430,320,1010,950),1)
  if q>46:text_center(im,'こういう小さいことが\n安心感につながる。',700,51)
  if q>78:rr(d,(100,1020,980,1135),22,NAVY); d.text((540,1078),'結婚相手としての信頼感 ◎',font=font(40,True),fill=WHITE,anchor='mm')
 elif f<720:
  q=f-570; badge(d,'05','一緒にいる時の安心感'); sprite(im,4,(390,820,1030,1370),1)
  if q<53:
   rr(d,(70,245,600,320),18,(235,235,235)); d.text((335,282),'会話を盛り上げなきゃ！',font=font(28,True),fill=GRAY,anchor='mm'); rr(d,(70,340,600,415),18,(235,235,235)); d.text((335,377),'面白いこと言わなきゃ！',font=font(28,True),fill=GRAY,anchor='mm')
  if q>42:d.text((70,510),'無理に面白くなくてOK。',font=font(47,True),fill=PINK)
  y=620
  for i,t in enumerate(['ちゃんと話を聞く','質問する','否定しない']):
   if q>56+i*13:chip(d,70,y+i*90,t,True)
  if q>102:rr(d,(70,1400,940,1515),22,NAVY); d.text((505,1457),'“話しやすい男性”は強い。',font=font(41,True),fill=WHITE,anchor='mm')
 elif f<840:
  q=f-720; d.rectangle((0,18,W,H),fill=WHITE)
  if q<70:text_center(im,'女性が見ているのは\nスペックだけじゃない。',220,59); underline(d,420,570)
  if q>43:rr(d,(90,580,990,780),25,NAVY); d.multiline_text((140,615),'この人と一緒にいたら\n安心して生活できそう？',font=font(43,True),fill=WHITE,spacing=14)
  if q>90:text_center(im,'結婚相手として見られる男性は\nここが伝わってる。',940,46); underline(d,1090,580)
  sprite(im,5,(550,1120,1040,1790),fade(q,73))
 else:
  q=f-840; d.ellipse((510,430,570,480),outline=PINK,width=5); d.arc((475,455,540,515),200,340,fill=PINK,width=5); d.arc((540,455,605,515),200,340,fill=PINK,width=5); d.text((540,600),'あいとわ',font=font(91,True),fill=NAVY,anchor='mm'); d.text((540,690),'marriage concierge',font=font(31),fill=NAVY,anchor='mm'); d.text((540,930),'恋愛下手は、結婚上手。',font=font(49,True),fill=PINK,anchor='mm'); d.line((230,1030,850,1030),fill=PINK,width=4); d.multiline_text((540,1110),'男性の婚活も、\n一緒に作戦会議します。',font=font(39,True),fill=NAVY,spacing=20,anchor='ma',align='center')
 return im.convert('RGB')

ff=imageio_ffmpeg.get_ffmpeg_exe(); out='work/aitowa_silent.mp4'
cmd=[ff,'-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',out]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i in range(N):
 im=render(i)
 if i in [45,150,270,390,510,645,780,855]: im.save(f'work/frames/frame_{i:03d}.png')
 p.stdin.write(im.tobytes())
 if i%90==0: print(f'{i}/{N}',flush=True)
p.stdin.close(); rc=p.wait()
if rc: raise SystemExit(rc)
print(out)
