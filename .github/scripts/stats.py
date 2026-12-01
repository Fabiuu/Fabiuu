import json,os,urllib.request,collections
T=os.environ['GH_TOKEN'];U='Fabiuu'
def g(u):
    r=urllib.request.Request('https://api.github.com'+u,headers={'Authorization':'Bearer '+T,'Accept':'application/vnd.github+json'})
    return json.load(urllib.request.urlopen(r))
repos=[r for r in g(f'/users/{U}/repos?per_page=100') if not r['fork']]
langs=collections.Counter();stars=0;commits=0
for r in repos:
    stars+=r['stargazers_count']
    for k,v in g(f"/repos/{U}/{r['name']}/languages").items(): langs[k]+=v
    try:
        q=g(f"/repos/{U}/{r['name']}/contributors?per_page=100")
        commits+=sum(c['contributions'] for c in q if c.get('login')==U)
    except Exception: pass
skip={'HTML','CSS','Shell','Batchfile','PowerShell','Dockerfile','Makefile'}
top=[(k,v) for k,v in langs.most_common() if k not in skip][:6] or langs.most_common(6)
tot=sum(v for _,v in top) or 1
C=['#00e5ff','#7c4dff','#4b2bd6','#ff4081','#ffd740','#69f0ae']
bg='#0b0f2a'
def card(w,h,body,title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" rx="12" fill="{bg}"/><text x="24" y="38" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="18" font-weight="700" fill="#00e5ff">{title}</text>{body}</svg>'''
rows=[('Public projects',len(repos)),('Commits',commits),('Stars',stars),('Languages',len(langs))]
b=''.join(f'<text x="24" y="{80+i*30}" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="15" fill="#c9d1ff">{k}</text><text x="300" y="{80+i*30}" text-anchor="end" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="15" font-weight="700" fill="#ffffff">{v}</text>' for i,(k,v) in enumerate(rows))
os.makedirs('assets/stats',exist_ok=True)
open('assets/stats/stats.svg','w').write(card(330,200,b,"Fábio's GitHub"))
x=24;bar=''
for i,(k,v) in enumerate(top):
    w=(v/tot)*282; bar+=f'<rect x="{x:.1f}" y="56" width="{w:.1f}" height="10" fill="{C[i]}"/>'; x+=w
leg=''.join(f'<circle cx="{30+(i%2)*150}" cy="{92+(i//2)*28}" r="5" fill="{C[i]}"/><text x="{42+(i%2)*150}" y="{97+(i//2)*28}" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="13" fill="#c9d1ff">{k} {v*100/tot:.1f}%</text>' for i,(k,v) in enumerate(top))
open('assets/stats/top-langs.svg','w').write(card(330,200,bar+leg,'Top languages'))
