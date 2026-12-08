#!/usr/bin/env python3
"""5EB assembly from locked settings — replicates the 5EA pipeline exactly.
Inputs (this dir): ch1.wav ch2.wav ch3.wav (loudnormed), vo_b1..b4.wav (loudnormed),
bed.mp3 (brass_sprint_bed_v2), tag.mp3 (fl_drumtag). Output: s5eb_master.mp3 + plan.json + meta.txt
"""
import json, subprocess, sys, os

D = os.path.dirname(os.path.abspath(__file__))
def dur(f):
    return float(subprocess.check_output(["ffprobe","-v","quiet","-show_entries","format=duration","-of","csv=p=0",os.path.join(D,f)]).strip())

S = dict(gap=0.75, ramp=6.0, leadIn=3.0, duckFade=3.0, duck=0.40, bridge=0.55, endPad=1.0, flGain=0.80, flTrim=2.0)
R2 = S["ramp"]/2

d = {k: dur(f) for k,f in [("b1","vo_b1.wav"),("b2","vo_b2.wav"),("b3","vo_b3.wav"),("b4","vo_b4.wav"),
                            ("ch1","ch1.wav"),("ch2","ch2.wav"),("ch3","ch3.wav"),("bed","bed.mp3"),("tag","tag.mp3")]}

m=[]; voice=[]; content=[]
# intro: bed full leadIn, duck under entire intro VO
t_vo1 = S["leadIn"]
introEnd = t_vo1 + d["b1"]
ch1_at = introEnd + S["gap"]
m.append([0, S["leadIn"], 1, 1])
m.append([S["leadIn"], S["leadIn"]+S["duckFade"], 1, S["duck"]])
j = (introEnd + ch1_at)/2
m.append([S["leadIn"]+S["duckFade"], j-R2, S["duck"], S["duck"]])
m.append([j-R2, j+R2, S["duck"], 0])
voice.append(["vo_b1", t_vo1]); content.append(["ch1", ch1_at])

def bridge(ch_end, vo, key):
    vo_at = ch_end + S["gap"]
    vo_end = vo_at + d[key]
    nxt_at = vo_end + S["gap"]
    j1 = (ch_end + vo_at)/2
    j2 = (vo_end + nxt_at)/2
    m.append([j1-R2, j1+R2, 0, S["bridge"]])
    m.append([j1+R2, j2-R2, S["bridge"], S["bridge"]])
    m.append([j2-R2, j2+R2, S["bridge"], 0])
    voice.append([vo, vo_at])
    return nxt_at

ch1_end = ch1_at + d["ch1"]
ch2_at = bridge(ch1_end, "vo_b2", "b2"); content.append(["ch2", ch2_at])
ch2_end = ch2_at + d["ch2"]
ch3_at = bridge(ch2_end, "vo_b3", "b3"); content.append(["ch3", ch3_at])
ch3_end = ch3_at + d["ch3"]

# outro: ramp in to duck level, VO rides bed, rise to full endPad, hold 1s, drum tag, end
vo4_at = ch3_end + S["gap"]
j = (ch3_end + vo4_at)/2
m.append([j-R2, j+R2, 0, S["duck"]])
vo4_end = vo4_at + d["b4"]
m.append([j+R2, vo4_end, S["duck"], S["duck"]])
m.append([vo4_end, vo4_end+S["endPad"], S["duck"], 1])
m.append([vo4_end+S["endPad"], vo4_end+S["endPad"]+1.0, 1, 1])
tagAt = vo4_end + S["endPad"] + 1.0
m.append([tagAt, tagAt+0.4, 1, 0])
voice.append(["vo_b4", vo4_at])
total = tagAt + S["flTrim"] + 0.15

plan = dict(m=m, voice=voice, content=content, tagAt=tagAt, total=total,
            chapter_starts={c:t for c,t in content}, introEnd=introEnd, outroAt=vo4_at, durations=d)
json.dump(plan, open(os.path.join(D,"plan.json"),"w"), indent=1)

# bed volume expression (piecewise linear between segments, 0 where undefined except segments)
def seg_expr(t0,t1,l0,l1):
    if l0==l1: return f"between(t,{t0},{t1})*{l0}"
    return f"between(t,{t0},{t1})*({l0}+({l1}-{l0})*(t-{t0})/({t1}-{t0}))"
# fill holds between listed segments: m covers all nonzero regions; outside -> 0
expr = "+".join(seg_expr(*s) for s in m)
open(os.path.join(D,"vol_expr.txt"),"w").write(expr)

ad = lambda t: str(int(round(t*1000)))
inputs=["-stream_loop","-1","-i","bed.mp3","-i","vo_b1.wav","-i","vo_b2.wav","-i","vo_b3.wav","-i","vo_b4.wav",
        "-i","ch1.wav","-i","ch2.wav","-i","ch3.wav","-i","tag.mp3"]
fc=[]
fc.append(f"[0:a]atrim=0:{total},volume='{expr}':eval=frame[bed]")
names=["vo_b1","vo_b2","vo_b3","vo_b4"]
for i,(nm,at) in enumerate(voice):
    fc.append(f"[{i+1}:a]adelay={ad(at)}|{ad(at)}[v{i}]")
for i,(nm,at) in enumerate(content):
    fc.append(f"[{i+5}:a]adelay={ad(at)}|{ad(at)}[c{i}]")
fc.append(f"[8:a]atrim=0:{S['flTrim']},volume={S['flGain']},adelay={ad(tagAt)}|{ad(tagAt)}[tg]")
fc.append("[bed][v0][v1][v2][v3][c0][c1][c2][tg]amix=inputs=9:normalize=0:duration=longest[mix]")
fc.append(f"[mix]atrim=0:{total},loudnorm=I=-16:TP=-1.5:LRA=11[out]")
cmd=["ffmpeg","-y","-loglevel","error"]+inputs+["-filter_complex",";".join(fc),"-map","[out]","-ar","44100","-c:a","libmp3lame","-b:a","192k",os.path.join(D,"s5eb_master.mp3")]
subprocess.run(cmd, cwd=D, check=True)
print("master done:", dur("s5eb_master.mp3"), "s · plan total", round(total,2))
print(json.dumps({k:round(t,2) for k,t in plan["chapter_starts"].items()} | {"outroAt":round(vo4_at,2),"tagAt":round(tagAt,2)}, indent=1))
