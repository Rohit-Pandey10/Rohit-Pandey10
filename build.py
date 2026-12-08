BG="#0C2340"; GRID="#17385E"; LINE="#8EC5FF"; TXT="#E8F1FA"; MUT="#7FA3C7"; HEAD="#143B66"; KEY="#FFC247"
MONO="ui-monospace,'SF Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"
SANS="'Segoe UI',Helvetica,Arial,sans-serif"

def svg(w,h,body,title):
    grid="".join(f'<path d="M{x} 0V{h}" stroke="{GRID}" stroke-width="1"/>' for x in range(0,w,30))
    grid+="".join(f'<path d="M0 {y}H{w}" stroke="{GRID}" stroke-width="1"/>' for y in range(0,h,30))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
            f'<title>{title}</title><rect width="{w}" height="{h}" rx="10" fill="{BG}"/>'
            f'<g opacity=".55">{grid}</g>{body}</svg>')

def t(x,y,s,size=14,fill=TXT,font=MONO,weight=400,anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'

def table(x,y,w,name,rows,rowh=30,keyrow=True):
    h=34+rowh*len(rows)
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>'
    o+=f'<path d="M{x} {y+34}V{y+6}a6 6 0 0 1 6 -6H{x+w-6}a6 6 0 0 1 6 6V{y+34}Z" fill="{HEAD}" stroke="{LINE}" stroke-width="1.5"/>'
    o+=t(x+14,y+22,name,15,TXT,MONO,700)
    for i,(k,v,pk) in enumerate(rows):
        ry=y+34+rowh*i
        if i: o+=f'<path d="M{x} {ry}H{x+w}" stroke="{GRID}" stroke-width="1"/>'
        o+=t(x+14,ry+20,"PK" if pk else "",11,KEY,MONO,700)
        o+=t(x+44,ry+20,k,13,MUT)
        o+=t(x+w-14,ry+20,v,13,TXT,MONO,400,"end")
    return o,h

# HERO
b=""
b+=t(40,52,"Rohit Pandey",34,TXT,SANS,700)
b+=t(40,78,"Computer Engineering, DJSCE Mumbai. Web apps and developer tools.",14,MUT,SANS)
o1,h1=table(40,104,380,"developer",[("id","rohit_pandey10",True),("studying","Computer Engineering",False),("builds","web apps, dev tools",False),("contest_lang","C++",False)])
o2,h2=table(520,104,340,"projects",[("pdf","Clinch",False),("resume","JakeResume",False),("brand","BrandLoom",False),("cp stats","Portfolio",False)])
b+=o1+o2
# relation: developer.id -> projects (1 to many)
yy=104+34+15
b+=f'<path d="M420 {yy}H470V{yy+30}H520" fill="none" stroke="{KEY}" stroke-width="1.8"/>'
b+=t(428,yy-6,"1",12,KEY,MONO,700)
b+=f'<path d="M505 {yy+22}L520 {yy+30}L505 {yy+38}M505 {yy+30}H520" fill="none" stroke="{KEY}" stroke-width="1.8"/>'
b+=t(40,296,"SELECT * FROM projects WHERE live = true;",14,KEY,MONO,700)
b+=t(40,318,"-- 4 rows",12,MUT)
open("assets/hero.svg","w").write(svg(900,340,b,"Rohit Pandey, Computer Engineering student building web apps and developer tools"))

# NUMBERS (result set)
cols=[("live_products","4"),("cp_platforms_tracked","4"),("brand_interview_steps","7"),("server_uploads_in_clinch","0")]
w=900;cw=w/4
b=""
b+=f'<rect x="20" y="20" width="860" height="100" rx="6" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>'
b+=f'<path d="M20 52V26a6 6 0 0 1 6 -6H874a6 6 0 0 1 6 6V52Z" fill="{HEAD}" stroke="{LINE}" stroke-width="1.5"/>'
for i,(k,v) in enumerate(cols):
    cx=20+215*i+107.5
    if i: b+=f'<path d="M{20+215*i} 20V120" stroke="{GRID}" stroke-width="1"/>'
    b+=t(cx,41,k,12,TXT,MONO,700,"middle")
    b+=t(cx,95,v,38,KEY if i==3 else TXT,SANS,700,"middle")
open("assets/numbers.svg","w").write(svg(900,140,b,"4 live products, 4 competitive programming platforms tracked, 7 brand interview steps, 0 server uploads in Clinch"))

# PROJECTS
cards=[("Clinch","PDF toolkit that runs in the browser. Merge, compress, OCR and encrypt with no uploads.","React · TypeScript · WebAssembly"),
("JakeResume","LaTeX resume editor with page-budget checks and Overleaf export.","JavaScript · LaTeX"),
("BrandLoom","Seven-step interview that turns answers into brand copy and design tokens.","JavaScript · Groq · Gemini"),
("Portfolio","Personal site that caches Codeforces, LeetCode, CodeChef and AtCoder stats.","JavaScript · MongoDB")]
import textwrap
b=""
for i,(n,d,s) in enumerate(cards):
    x=20+i%2*440; y=20+i//2*190; w=420; h=170
    b+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>'
    b+=f'<path d="M{x} {y+36}V{y+6}a6 6 0 0 1 6 -6H{x+w-6}a6 6 0 0 1 6 6V{y+36}Z" fill="{HEAD}" stroke="{LINE}" stroke-width="1.5"/>'
    b+=t(x+16,y+24,n,16,TXT,MONO,700)
    b+=f'<circle cx="{x+w-60}" cy="{y+19}" r="4.5" fill="{KEY}"/>'+t(x+w-48,y+23,"live",12,MUT)
    for j,line in enumerate(textwrap.wrap(d,44)):
        b+=t(x+16,y+66+j*22,line,14,TXT,SANS)
    b+=t(x+16,y+h-18,s,12,KEY,MONO,700)
open("assets/projects.svg","w").write(svg(900,400,b,"Four live projects: Clinch, JakeResume, BrandLoom and Portfolio"))

# STACK
rows=[("languages","C++, JavaScript, TypeScript, Python, SQL",False),("web","React, Node.js, Express, Tailwind CSS, MongoDB, PostgreSQL",False),("tools","Docker, Git, LaTeX, Vercel",False)]
o,h=table(20,20,860,"stack",rows,34)
open("assets/stack.svg","w").write(svg(900,h+40,o,"Stack: languages, web and tools"))

# SECTION HEADERS + DIVIDER + FOOTER
for name,label in [("projects","projects"),("stack","stack"),("links","find me")]:
    b=f'<rect x="20" y="14" width="5" height="26" fill="{KEY}"/>'+t(36,34,f"-- {label}",20,TXT,MONO,700)
    open(f"assets/h-{name}.svg","w").write(svg(900,54,b,label))
b=t(450,36,"COMMIT;",18,KEY,MONO,700,"middle")+t(450,60,"Thanks for reading.",13,MUT,SANS,400,"middle")
open("assets/footer.svg","w").write(svg(900,80,b,"COMMIT. Thanks for reading."))
