"""Unconditional five-card category frequencies. No player decisions or game state."""
import csv
from itertools import combinations, islice
from math import comb
from pathlib import Path
import numpy as np
from scipy.stats import chisquare

OUT = Path('results')
LABELS = ['High card','One pair','Two pair','Three of a kind','Straight',
          'Flush','Full house','Four of a kind','Straight flush']
COUNTS = np.array([(comb(13,5)-10)*(4**5-4),13*6*comb(12,3)*4**3,
    comb(13,2)*6**2*11*4,13*4*comb(12,2)*4**2,10*(4**5-4),
    (comb(13,5)-10)*4,13*4*12*6,13*12*4,10*4])
P = COUNTS / comb(52,5)

def histogram(cards):
    # Rank-major encoding, deuce=0 through ace=12.
    ranks = np.sort(cards//4,axis=1)
    same = np.diff(ranks,axis=1)==0
    repeats = same.sum(axis=1)
    triple = (same[:,:-1]&same[:,1:]).any(axis=1)
    quad = (ranks[:,0]==ranks[:,3])|(ranks[:,1]==ranks[:,4])
    wheel = (ranks[:,3]==3)&(ranks[:,4]==12)
    straight = (repeats==0)&((ranks[:,4]-ranks[:,0]==4)|wheel)
    flush = (cards%4==cards[:,0:1]%4).all(axis=1)
    kind = np.select([straight&flush,quad,repeats==3,flush,straight,triple,repeats==2,repeats==1],
                     [8,7,6,5,4,3,2,1],default=0)
    return np.bincount(kind,minlength=9)

def census():
    it = combinations(range(52),5)
    total = np.zeros(9,dtype=int)
    while block:=list(islice(it,50000)):
        total += histogram(np.asarray(block,dtype=np.int16))
    return total

def sample(rng,n):
    # Reject entire rows with duplicate physical cards. Restore the deck after each row.
    total = np.zeros(9,dtype=int)
    while n:
        x=rng.integers(0,52,(min(60000,int(1.25*n)+12),5),dtype=np.int16)
        x=x[(np.diff(np.sort(x,axis=1),axis=1)>0).all(axis=1)][:n]
        total+=histogram(x)
        n-=len(x)
    return total

def entropy(p):
    v=p[p>0]
    return -np.sum(v*np.log2(v))

def write(name,header,rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(header.split(','))
        w.writerows(rows)

def run():
    OUT.mkdir(exist_ok=True)
    exact=census()
    np.testing.assert_array_equal(exact,COUNTS)
    seeds=np.random.SeedSequence(51293).spawn(129)
    observed=sample(np.random.default_rng(seeds[0]),1000000)
    write('categories.csv','category,formula,enumerated,probability,sample_count,sample_probability',
          zip(LABELS,COUNTS,exact,P,observed,observed/1e6))
    chi,p=chisquare(observed,1e6*P)
    print(observed,chi,p,entropy(P),entropy(observed/1e6),abs(observed/1e6-P).sum()/2)
    write('diagnostics.csv','chi_square,df,p_value,exact_bits,sample_bits,tv',
          [[chi,8,p,entropy(P),entropy(observed/1e6),abs(observed/1e6-P).sum()/2]])
    rows=[]
    for i,seed in enumerate(seeds[1:]):
        rng=np.random.default_rng(seed)
        prev=0
        counts=np.zeros(9,dtype=int)
        for n in [100,1000,10000,100000]:
            counts+=sample(rng,n-prev)
            rows.append([i,n,abs(counts/n-P).sum()/2,counts[-1],entropy(counts/n)])
            prev=n
    write('runs.csv','replicate,n,tv,straight_flush_count,bits',rows)
    summary=[]
    for n in [100,1000,10000,100000]:
        a=np.array([r for r in rows if r[1]==n])
        summary.append([n,a[:,2].mean(),*np.quantile(a[:,2],[.1,.9]),
            int(sum(a[:,3]==0)),(1-P[-1])**n,a[:,4].mean()])
    write('convergence.csv','n,mean_tv,p10,p90,zero_runs,zero_probability,mean_bits',summary)
    for r in summary:print(*r)
if __name__=='__main__':run()
