import os, heapq
def main():
    f='/input/'+os.listdir('/input')[0]
    data=open(f).read().split()
    i=0
    N=int(data[i]); M=int(data[i+1]); Q=int(data[i+2]); i+=3
    adj=[[] for _ in range(N)]
    for _ in range(M):
        u=int(data[i]); v=int(data[i+1]); w=int(data[i+2]); i+=3
        adj[u].append((v,w))
    qs=[]
    bys={}
    for k in range(Q):
        s=int(data[i]); t=int(data[i+1]); i+=2
        qs.append((s,t))
        bys.setdefault(s,[]).append((t,k))
    ans=[None]*Q
    for s,ts in bys.items():
        dist={s:0}
        settled={}
        h=[(0,s)]
        targets=set(t for t,_ in ts)
        done=0
        while h:
            d,u=heapq.heappop(h)
            if d>dist.get(u,10**30): continue
            if u in targets and u not in settled:
                settled[u]=d; done+=1
                if done==len(targets): break
            for v,w in adj[u]:
                nd=d+w
                if nd<dist.get(v,10**30):
                    dist[v]=nd
                    heapq.heappush(h,(nd,v))
        for t,k in ts:
            ans[k]=str(settled[t]) if t in settled else '-1'
    open('/output/'+os.listdir('/input')[0].replace('.in','.out'),'w').write('\n'.join(ans)+'\n')
main()
