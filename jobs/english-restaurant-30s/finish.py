import json,pathlib,subprocess
p=pathlib.Path(__file__).parent
slides=json.loads((p/'lesson.json').read_text())
args=['ffmpeg','-y','-v','error']
filters=[]
for i,s in enumerate(slides):
 args+=['-i',str(p/f'voice-{i}.mp3')]
 d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p/f'voice-{i}.mp3')]))
 assert d+.15 <= s['end']-s['start'], (i,d)
 filters.append(f'[{i}:a]adelay={round((s["start"]+.15)*1000)}:all=1[a{i}]')
filters.append(''.join(f'[a{i}]' for i in range(len(slides)))+f'amix=inputs={len(slides)}:normalize=0,apad,atrim=duration=30[out]')
subprocess.run(args+['-filter_complex',';'.join(filters),'-map','[out]','-ar','48000',str(p/'narration.wav')],check=True)
def stamp(t):return f'00:00:{int(t):02d},000'
srt='\n\n'.join(f'{i+1}\n{stamp(s["start"])} --> {stamp(s["end"])}\n{s["en"].replace(chr(10)," ")}\n{s["vi"]}' for i,s in enumerate(slides))
(p/'restaurant-english.srt').write_text(srt+'\n')
