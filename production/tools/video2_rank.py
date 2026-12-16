import json
w=json.load(open('research/data/video2_bases_weather_1967.json'))
att={'Udorn':1,'Ubon':3,'U-Tapao':1,'Korat':0,'Takhli':0,'Nakhon Phanom':0}
bases=list(att)
def ranks(vals):  # 1 = easiest, average ranks for ties
    s=sorted(vals.items(),key=lambda x:x[1]); r={}; i=0
    while i<len(s):
        j=i
        while j+1<len(s) and s[j+1][1]==s[i][1]: j+=1
        for k in range(i,j+1): r[s[k][0]]=(i+j)/2+1
        i=j+1
    return r
R={'heat':ranks({b:w[b]['hot_high'] for b in bases}),'rain':ranks({b:w[b]['rain'] for b in bases}),
   'remote':ranks({b:w[b]['mi_bkk'] for b in bases}),'attacks':ranks(att)}
tot={b:sum(R[m][b] for m in R) for b in bases}
for b in sorted(bases,key=lambda b:tot[b]): print(f"{b:14s} heat {R['heat'][b]:>3} rain {R['rain'][b]:>3} remote {R['remote'][b]:>3} attacks {R['attacks'][b]:>3}  total {tot[b]}")
