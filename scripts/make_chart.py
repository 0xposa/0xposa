import json, urllib.request, os
q='query{user(login:"0xposa"){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':q}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
d=json.load(urllib.request.urlopen(req))
days=[x for w in d['data']['user']['contributionsCollection']['contributionCalendar']['weeks'] for x in w['contributionDays']][-180:]
W,H=900,260; pad=30; mx=max(x['contributionCount'] for x in days) or 1
pts=[f"{pad+i*(W-2*pad)/(len(days)-1):.1f},{H-pad-(x['contributionCount']/mx)*(H-2*pad):.1f}" for i,x in enumerate(days)]
line=' '.join(pts); area=f"{pad},{H-pad} "+line+f" {W-pad},{H-pad}"
grid=''.join(f'<line x1="{pad}" y1="{pad+i*(H-2*pad)/4}" x2="{W-pad}" y2="{pad+i*(H-2*pad)/4}" stroke="#1f2937"/>' for i in range(5))
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="#0b0e11" rx="12"/>{grid}<polygon points="{area}" fill="#22c55e" opacity="0.18"/><polyline points="{line}" fill="none" stroke="#22c55e" stroke-width="2.5" stroke-linejoin="round"/><text x="{pad}" y="22" fill="#e5e7eb" font-family="monospace" font-size="15">0xposa commits, last 180 days</text><text x="{W-pad}" y="22" fill="#22c55e" font-family="monospace" font-size="15" text-anchor="end">max {mx}/day</text></svg>'
open('commit-chart.svg','w').write(svg)
