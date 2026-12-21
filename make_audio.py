import os, math, wave, struct, subprocess, sys
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'work','pydeps'))
import imageio_ffmpeg
os.makedirs('work/audio',exist_ok=True)
segments=[
('00','条件は悪くないのに、なぜか交際が続かない。女性は実は、こんなところを見ています。'),
('03','一つ目。自分以外の人への態度。店員さんへの接し方も、意外と見られています。'),
('07','二つ目。予定外の時の対応。イライラするより、じゃあどうしよう、と動ける人は安心です。'),
('11','三つ目。意見が違う時。意見が同じかより、落ち着いて話し合えるかが大切です。'),
('15','四つ目。時間、連絡、言ったこと。小さい約束を守ることが、信頼につながります。'),
('19','五つ目。一緒にいる時の安心感。面白くしようと頑張らなくて大丈夫。話を聞いて、質問して、否定しない。話しやすい男性は強いです。'),
('24','女性が見ているのは、スペックだけではありません。この人と安心して生活できそうか。そこが伝わる男性は、結婚相手として選ばれます。')]
for tag,txt in segments:
 subprocess.run(['say','-v','Kyoko','-r','285','-o',f'work/audio/narr_{tag}.aiff',txt],check=True)

# Gentle original ambient BGM: soft major-seventh arpeggio, no borrowed music.
sr=44100; dur=29.0; chords=[(220.0,277.18,329.63,415.30),(196.0,246.94,293.66,369.99),(174.61,220.0,261.63,329.63),(196.0,246.94,329.63,369.99)]
with wave.open('work/audio/bgm.wav','w') as w:
 w.setparams((2,2,sr,int(sr*dur),'NONE',''))
 for i in range(int(sr*dur)):
  t=i/sr; chord=chords[int(t/4)%4]; v=0.0
  for j,hz in enumerate(chord):
   gate=(.5+.5*math.sin(2*math.pi*(t*1.5-j*.25)))**3
   v += math.sin(2*math.pi*hz*t)*gate/(j+2)
  v += .22*math.sin(2*math.pi*110*t)
  fade=min(1,t/1.2,(dur-t)/1.2); s=int(max(-1,min(1,v*.085*fade))*32767)
  w.writeframesraw(struct.pack('<hh',s,s))

ff=imageio_ffmpeg.get_ffmpeg_exe()
inputs=['-i','work/aitowa_silent.mp4','-i','work/audio/bgm.wav']
for tag,_ in segments: inputs += ['-i',f'work/audio/narr_{tag}.aiff']
starts=[0,3000,7000,11000,15000,19000,24000]
parts=['[1:a]volume=0.16[bg]']
for i,ms in enumerate(starts,2): parts.append(f'[{i}:a]adelay={ms}|{ms},volume=1.35[n{i}]')
mix='[bg]'+''.join(f'[n{i}]' for i in range(2,9))+f'amix=inputs=8:duration=longest:normalize=0,alimiter=limit=0.95[aout]'
fc=';'.join(parts+[mix])
cmd=[ff,'-y']+inputs+['-filter_complex',fc,'-map','0:v:0','-map','[aout]','-c:v','copy','-c:a','aac','-b:a','192k','-t','29','-movflags','+faststart','outputs/aitowa_mens_marriage_reel.mp4']
subprocess.run(cmd,check=True)
