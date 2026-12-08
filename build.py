MONO="ui-monospace,'SF Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"
SANS="-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
STYLE=("<style>.t{fill:#fff}.m{fill:#8b949e}.f{fill:#fff}.inv{fill:#000}.l{stroke:#fff}.h{stroke:#30363d}"
"@media (prefers-color-scheme: light){.t{fill:#000}.m{fill:#57606a}.f{fill:#000}.inv{fill:#fff}.l{stroke:#000}.h{stroke:#d0d7de}}</style>")

def svg(w,h,body,title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{STYLE}{body}</svg>')

def t(x,y,s,size=14,cls="t",font=MONO,weight=400,anchor="start"):
    return f'<text x="{x}" y="{y}" class="{cls}" font-family="{font}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>'

def table(x,y,w,name,rows,rowh=30,bold=False,pk_first=False):
    h=34+rowh*len(rows)
    ec="l" if bold else "h"
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" class="{ec}" stroke-width="{1.5 if bold else 1}"/>'
    if bold:
        o+=f'<path d="M{x} {y+34}V{y+6}a6 6 0 0 1 6 -6H{x+w-6}a6 6 0 0 1 6 6V{y+34}Z" class="f"/>'
        o+=t(x+14,y+22,name,15,"inv",MONO,700)
    else:
        o+=f'<path d="M{x} {y+34}H{x+w}" class="h" stroke-width="1"/>'
        o+=t(x+14,y+22,name,14,"t",MONO,700)
    for i,(k,v) in enumerate(rows):
        ry=y+34+rowh*i
        if i: o+=f'<path d="M{x} {ry}H{x+w}" class="h" stroke-width="1"/>'
        o+=t(x+14,ry+20,k,13,"m")
        o+=t(x+w-14,ry+20,v,13,"t",MONO,400,"end")
    return o,h

# HERO (the one bold element)
b=t(4,44,"Rohit Pandey",38,"t",SANS,700)
b+=t(4,70,"Computer Engineering at DJSCE Mumbai. I build web apps and developer tools.",15,"m",SANS)
o1,_=table(4,100,400,"developer",[("id","rohit_pandey10"),("studying","Computer Engineering"),("builds","web apps, dev tools"),("contest_lang","C++")],bold=True)
o2,_=table(500,100,396,"projects",[("pdf","Clinch"),("resume","JakeResume"),("brand","BrandLoom"),("cp stats","Portfolio")],bold=True)
b+=o1+o2
yy=100+34+15
b+=f'<path d="M404 {yy}H452V{yy+30}H500" fill="none" class="l" stroke-width="1.6"/>'
b+=f'<path d="M486 {yy+22}L500 {yy+30}L486 {yy+38}" fill="none" class="l" stroke-width="1.6"/>'
b+=t(410,yy-6,"1",12,"t",MONO,700)+t(480,yy+17,"n",12,"t",MONO,700)
b+=t(4,292,"SELECT * FROM projects WHERE live = true;",14,"t",MONO,700)
open("assets/hero.svg","w").write(svg(900,310,b,"Rohit Pandey, Computer Engineering student building web apps and developer tools"))

# NUMBERS (quiet)
cols=[("live_products","4"),("cp_platforms_tracked","4"),("brand_interview_steps","7"),("server_uploads_in_clinch","0")]
cw=224
b=f'<rect x="4" y="4" width="892" height="96" rx="6" fill="none" class="h" stroke-width="1"/>'
for i,(k,v) in enumerate(cols):
    cx=4+cw*i+cw/2
    if i: b+=f'<path d="M{4+cw*i} 4V100" class="h" stroke-width="1"/>'
    b+=t(cx,32,k,12,"m",MONO,400,"middle")+t(cx,80,v,38,"t",SANS,700,"middle")
open("assets/numbers.svg","w").write(svg(900,104,b,"4 live products, 4 competitive programming platforms tracked, 7 brand interview steps, 0 server uploads in Clinch"))

# PROJECTS (quiet cards)
import textwrap
cards=[("Clinch","PDF toolkit that runs in the browser. Merge, compress, OCR and encrypt with no uploads.","React · TypeScript · WebAssembly"),
("JakeResume","LaTeX resume editor with page-budget checks and Overleaf export.","JavaScript · LaTeX"),
("BrandLoom","Seven-step interview that turns answers into brand copy and design tokens.","JavaScript · Groq · Gemini"),
("Portfolio","Personal site that caches Codeforces, LeetCode, CodeChef and AtCoder stats.","JavaScript · MongoDB")]
b=""
for i,(n,d,s) in enumerate(cards):
    x=4+i%2*448; y=4+i//2*176; w=444; h=164
    b+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" class="h" stroke-width="1"/>'
    b+=f'<path d="M{x} {y+38}H{x+w}" class="h" stroke-width="1"/>'
    b+=t(x+16,y+25,n,16,"t",MONO,700)
    b+=f'<circle cx="{x+w-58}" cy="{y+20}" r="4" class="f"/>'+t(x+w-46,y+24,"live",12,"m")
    for j,line in enumerate(textwrap.wrap(d,46)):
        b+=t(x+16,y+68+j*22,line,14,"t",SANS)
    b+=t(x+16,y+h-16,s,12,"m",MONO)
open("assets/projects.svg","w").write(svg(900,348,b,"Four live projects: Clinch, JakeResume, BrandLoom and Portfolio"))

# STACK
o,h=table(4,4,892,"stack",[("languages","C++, JavaScript, TypeScript, Python, SQL"),("web","React, Node.js, Express, Tailwind CSS, MongoDB, PostgreSQL"),("tools","Docker, Git, LaTeX, Vercel")],34)
open("assets/stack.svg","w").write(svg(900,h+8,o,"Stack: languages, web and tools"))
