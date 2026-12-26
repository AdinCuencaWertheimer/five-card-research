import csv,json
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from study import P,LABELS,OUT

def read(file):
    with (OUT/file).open() as f:return list(csv.DictReader(f))
a=read('categories.csv')
b=read('convergence.csv')
y=np.array([float(r['sample_probability']) for r in a])
n=np.array([int(r['n']) for r in b])
tv=np.array([float(r['mean_tv']) for r in b])
plt.rcParams.update({'font.size':11,'text.color':'#152e42','axes.spines.top':False,
'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False})
fig,(ax,ay)=plt.subplots(1,2,figsize=(13,5.9),layout='constrained')
ax.set_xscale('log')
ax.scatter(P*100,LABELS,s=95,color='#006f69',label='Exact')
ax.scatter(y*100,LABELS,s=35,marker='x',color='#ffb968',label='Simulated')
ax.invert_yaxis()
ax.set(title='A million draws track the exact distribution',xlabel='Frequency (%) · logarithmic scale')
ax.legend(loc='lower right')
ay.loglog(n,tv,'o-',color='#006f69',lw=3,label='Mean error')
ay.fill_between(n,*[[float(r[k]) for r in b] for k in ['p10','p90']],color='#a9dfd6',alpha=.6,label='10th–90th percentile')
ay.loglog(n,tv[0]*np.sqrt(n[0]/n),'--',color='#bd531e',label='Inverse square root reference')
ay.set(title='Overall error falls as samples grow',xlabel='Hands per run',ylabel='Total variation distance')
ay.legend()
for x in (ax,ay):x.grid(alpha=.22);x.set_axisbelow(True)
fig.savefig(OUT/'comparison.png',dpi=155)
page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Sampling Lab</title>
<style>body{background:#f5f4eb;color:#153343;font:17px/1.5 system-ui;max-width:850px;margin:5% auto;padding:18px}h1{font-size:clamp(32px,5vw,52px);line-height:1.1}input{width:100%;accent-color:#007971}section{padding:22px;background:white;border-radius:14px;margin:18px 0}b{color:#007971;font-size:25px}i{display:inline-block;height:16px;width:16px;margin:2px;background:#0b766e;border-radius:3px}#grid{display:grid;grid-template-columns:repeat(16,1fr);max-width:490px}i{width:auto}small{color:#4c6070}</style>
<small>PROBABILITY LAB &nbsp; / &nbsp; FIVE-CARD SAMPLES</small><h1>When a rare category disappears</h1>
<p>Each square represents one of 128 simulation runs. Move the slider to see which runs still have zero straight flushes.</p>
<section><label for="s">Hands per run · <b id="n"></b></label><input type="range" min="0" max="3" value="2" id="s"><div id="grid"></div><p id="count"></p><small>Teal = at least one occurrence. Orange = none. Each run grows from the same starting sample as you move right.</small></section><section id="err"></section>
<script>const runs=RUNS,summary=SUMMARY,$=k=>document.getElementById(k);
function draw(){let r=summary[+$('s').value];$('n').textContent=(+r.n).toLocaleString('en-US');$('grid').innerHTML=runs.filter(x=>x.n==r.n).map(x=>'<i title="Run '+(+x.replicate+1)+' : '+x.straight_flush_count+'" style="background:'+(+x.straight_flush_count?'#007971':'#da692f')+'"></i>').join('');
$('count').textContent=r.zero_runs+' of 128 runs had none. The exact probability of zero is '+(100*r.zero_probability).toFixed(2)+'%.';$('err').innerHTML='Mean total variation distance<br><b>'+(+r.mean_tv).toFixed(5)+'</b><p>Zero would mean the simulated frequencies match the exact distribution in all nine categories.</p>'}
$('s').oninput=draw;draw()</script></html>"""
Path('explorer.html').write_text(page.replace('RUNS',json.dumps(read('runs.csv'))).replace('SUMMARY',json.dumps(b)),encoding='utf8')
