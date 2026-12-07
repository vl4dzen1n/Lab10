from pathlib import Path
import re, json, html, io
import cairosvg
from PIL import Image
R=Path(__file__).resolve().parents[1]/'Laboratory10'/'Diagrams'
BLUE='#b9def0'; BORDER='#25303a'
class Drawing:
    def __init__(self,w,h):self.w=w;self.h=h;self.s=[]
    def add(self,s):self.s.append(s)
    def text(self,x,y,s,size=18,anchor='middle',bold=False,italic=False):
        self.add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{"bold" if bold else "normal"}" font-style="{"italic" if italic else "normal"}">{html.escape(s)}</text>')
    def lines(self,x,y,ss,size=18,step=22):
        for i,s in enumerate(ss):self.text(x,y+i*step,s,size)
    def rect(self,x,y,w,h,fill=BLUE,rx=0):self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{BORDER}" stroke-width="1.7"/>')
    def path(self,pts,arrow='',dash=False,start=''):
        d='M'+' L'.join(f'{x} {y}' for x,y in pts);self.add(f'<path d="{d}" fill="none" stroke="{BORDER}" stroke-width="1.7"'+(' stroke-dasharray="7 5"' if dash else '')+(f' marker-end="url(#{arrow})"' if arrow else '')+(f' marker-start="url(#{start})"' if start else '')+'/>')
    def circle(self,x,y,r,fill=BLUE):self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{BORDER}" stroke-width="1.7"/>')
    def actor(self,x,y,name):
        self.circle(x,y,13);self.path([(x,y+13),(x,y+59)]);self.path([(x-26,y+32),(x+26,y+32)]);self.path([(x-25,y+87),(x,y+59),(x+25,y+87)]);self.text(x,y+111,name,19,bold=True)
    def ellipse(self,x,y,rx,ry,ss):
        self.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{BLUE}" stroke="{BORDER}" stroke-width="1.7"/>');self.lines(x,y-(len(ss)-1)*11+6,ss)
    def finish(self,name):
        defs='''<defs><marker id="open" markerWidth="10" markerHeight="9" refX="9" refY="4.5" orient="auto-start-reverse"><path d="M0 0 L9 4.5 L0 9" fill="none" stroke="#25303a"/></marker><marker id="solid" markerWidth="10" markerHeight="9" refX="9" refY="4.5" orient="auto-start-reverse"><path d="M0 0 L9 4.5 L0 9 Z" fill="#25303a"/></marker><marker id="triangle" markerWidth="12" markerHeight="12" refX="11" refY="6" orient="auto-start-reverse"><path d="M0 0 L11 6 L0 12 Z" fill="white" stroke="#25303a"/></marker><marker id="diamond" markerWidth="13" markerHeight="9" refX="12" refY="4.5" orient="auto-start-reverse"><path d="M0 4.5 L6 0 L12 4.5 L6 9 Z" fill="#25303a" stroke="#25303a"/></marker><marker id="hollow" markerWidth="13" markerHeight="9" refX="12" refY="4.5" orient="auto-start-reverse"><path d="M0 4.5 L6 0 L12 4.5 L6 9 Z" fill="white" stroke="#25303a"/></marker></defs>'''
        # For start markers the reference point is at the node boundary, with the diamond extending outwards.
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">{defs}<rect width="100%" height="100%" fill="white"/><g font-family="DejaVu Sans, sans-serif" fill="#111820">'+''.join(self.s)+'</g></svg>'
        (R/(name+'.svg')).write_text(svg,encoding='utf-8'); png=cairosvg.svg2png(bytestring=svg.encode(),scale=1.65); Image.open(io.BytesIO(png)).convert('RGB').save(R/(name+'.jpeg'),quality=96,subsampling=0,optimize=True)

# Use case: one system boundary, roles rather than implementation classes.
d=Drawing(1360,880);d.rect(260,54,840,780,'#f1f8fc');d.text(680,87,'Университетская информационная система',24,bold=True)
left=[(465,180,['UC1. Просмотреть структуру','университета']),(465,365,['UC6. Назначить курс','преподавателю']),(465,545,['UC7. Добавить','учебный курс']),(465,725,['UC4. Просмотреть','учебные курсы'])]
right=[(885,180,['UC2. Просмотреть сведения','о сотрудниках']),(885,365,['UC5. Назначить сотрудника','на проект']),(885,545,['UC3. Просмотреть','проекты'])]
for y in [180,365,545]:d.path([(156,268),(298,y)])
d.path([(156,739),(298,725)])

for y in [180,365,545]:d.path([(1204,268),(1052,y)])
for x,y,s in left+right:d.ellipse(x,y,167,47,s)
d.actor(130,236,'Декан');d.actor(130,707,'Преподаватель');d.actor(1230,236,'Администратор')
d.finish('UseCase')
# Class diagrams: initial declarations from the source model, reverse from javap output.
raw=(R/'class-reverse.puml').read_text(); classes={}
for kind,name,body in re.findall(r'(abstract class|class) (\w+) \{\n(.*?)\n\}',raw,re.S):
    lines=body.splitlines(); classes[name]=(kind=='abstract class',[l.strip() for l in lines if '(' not in l],[l.strip() for l in lines if '(' in l])
initial=json.loads((R/'initial.json').read_text())
positions={'Main':(55,105,475),'University':(605,105,520),'Faculty':(1295,105,435),'Institute':(1295,490,435),'Employee':(55,525,475),'AdministrativeEmployee':(55,875,475),'ResearchAssociate':(605,740,520),'Participation':(1295,740,435),'Lecturer':(605,1120,520),'Course':(55,1120,475),'Project':(1295,1120,435)}
for reverse,name in [(False,'DiagrClass'),(True,'DIagrClassreverse')]:
    d=Drawing(1850,1480); d.text(925,38,'Диаграмма классов'+(' — обратное проектирование (javap)' if reverse else ' — проектная модель'),25,bold=True)
    boxes={}; data={}
    for c,(abs_,fs,ms) in classes.items():
        if not reverse:
            if c=='Main':continue
            # Initial fields and method signatures are declared in initial.json; omit accessors for the overview.
            spec=initial[c]
            def visibility(decl):
                v,rest=decl.split(' ',1);return {'public':'+','private':'-','protected':'#'}[v]+' '+rest
            fs=[visibility(f) for f in spec['attributes']]
            ms=[]
            for signature in spec['operations']:
                prefix,args=signature.split('(',1);args=args.rstrip(')');types=', '.join(a.rsplit(' ',1)[0] for a in args.split(', ') if a)
                if not re.search(r'\b(?:get|find)\w+$',prefix):ms.append(visibility(prefix)+'('+types+')')
        x,y,w=positions[c];h=36+max(1,len(fs))*22+8+max(1,len(ms))*22+8
        boxes[c]=(x,y,w,h);data[c]=(abs_,fs,ms)
    def pt(c,side,off=.5):
        x,y,w,h=boxes[c];return {'l':(x,y+h*off),'r':(x+w,y+h*off),'t':(x+w*off,y),'b':(x+w*off,y+h)}[side]
    def connect(a,sa,b,sb,way=(),start='',end='',labels=(),oa=.5,ob=.5,dash=False):
        p=pt(a,sa,oa);q=pt(b,sb,ob);d.path([p,*way,q],end,dash,start)
        for x,y,s in labels:d.text(x,y,s,15)
    # Place long registry associations outside the central hierarchy.
    if reverse:connect('Main','r','University','l',end='open',dash=True,oa=.36,ob=.17,labels=[(568,185,'uses')])
    connect('University','r','Faculty','l',start='diamond',oa=.12,ob=.38,labels=[(1146,145,'1'),(1270,145,'1..*'),(1210,132,'faculties')],way=[(1190,pt('University','r',.12)[1]),(1190,pt('Faculty','l',.38)[1])])
    connect('Faculty','b','Institute','t',start='diamond',labels=[(1533,pt('Faculty','b')[1]+30,'1'),(1537,480,'1..*'),(1560,440,'institutes')])
    connect('Faculty','l','Employee','t',oa=.82,ob=.88,way=[(1200,pt('Faculty','l',.82)[1]),(1200,650),(552,650),(552,500),(pt('Employee','t',.88)[0],500)],labels=[(1170,637,'dean'),(1230,pt('Faculty','l',.82)[1]-10,'0..1'),(485,510,'1')])
    connect('University','l','Employee','r',start='hollow',oa=.90,ob=.18,way=[(580,pt('University','l',.90)[1]),(580,pt('Employee','r',.18)[1])],labels=[(594,pt('University','l',.90)[1]-12,'1'),(550,pt('Employee','r',.18)[1]-10,'0..*')])
    connect('AdministrativeEmployee','t','Employee','b',end='triangle',oa=.5,ob=.5)
    connect('ResearchAssociate','l','Employee','r',end='triangle',oa=.2,ob=.84,way=[(565,pt('ResearchAssociate','l',.2)[1]),(565,pt('Employee','r',.84)[1])])
    connect('Lecturer','t','ResearchAssociate','b',end='triangle')
    connect('Institute','l','ResearchAssociate','r',start='hollow',oa=.67,ob=.12,way=[(1170,pt('Institute','l',.67)[1]),(1170,pt('ResearchAssociate','r',.12)[1])],labels=[(1260,pt('Institute','l',.67)[1]-12,'1..*'),(1150,pt('ResearchAssociate','r',.12)[1]-12,'0..*'),(1200,710,'affiliation')])
    connect('ResearchAssociate','r','Participation','l',start='diamond',oa=.65,ob=.55,way=[(1215,pt('ResearchAssociate','r',.65)[1]),(1215,pt('Participation','l',.55)[1])],labels=[(1150,pt('ResearchAssociate','r',.65)[1]-10,'1'),(1270,pt('Participation','l',.55)[1]-10,'0..*')])
    connect('Participation','b','Project','t',labels=[(1540,pt('Participation','b')[1]+24,'0..*'),(1540,1106,'1'),(1560,1050,'project')])
    connect('Lecturer','l','Course','r',oa=.7,ob=.6,way=[(565,pt('Lecturer','l',.7)[1]),(565,pt('Course','r',.6)[1])],labels=[(585,pt('Lecturer','l',.7)[1]-12,'0..*'),(550,pt('Course','r',.6)[1]-12,'1..*')])
    connect('University','t','Course','l',start='hollow',oa=.12,ob=.42,way=[(pt('University','t',.12)[0],68),(23,68),(23,pt('Course','l',.42)[1])],labels=[(640,92,'1'),(38,pt('Course','l',.42)[1]-12,'0..*')])
    connect('University','t','Project','r',start='hollow',oa=.88,ob=.55,way=[(pt('University','t',.88)[0],68),(1800,68),(1800,pt('Project','r',.55)[1])],labels=[(1082,92,'1'),(1760,pt('Project','r',.55)[1]-12,'0..*')])
    for c,(x,y,w,h) in boxes.items():
        abs_,fs,ms=data[c];d.rect(x,y,w,h,'#e1f1f9');d.rect(x,y,w,36,BLUE);d.text(x+w/2,y+24,c+(' {abstract}' if abs_ else ''),20,bold=True,italic=abs_)
        for j,s in enumerate(fs):d.text(x+10,y+56+j*22,s,16,'start')
        yy=y+36+max(1,len(fs))*22+8;d.path([(x,yy),(x+w,yy)])
        for j,s in enumerate(ms):d.text(x+10,yy+22+j*22,s,16,'start')
    d.finish(name)
# Sequence diagram, UC6. The error branch includes exceptions raised by all three checks.
d=Drawing(1510,890);d.text(755,35,'UC6 — Назначить курс преподавателю (основной сценарий)',25,bold=True)
xs=[130,460,850,1270];d.actor(xs[0],76,'Декан')
for x,n in zip(xs[1:],[':Main','u:University','l:Lecturer']):d.rect(x-125,80,250,48);d.text(x,110,n,20,bold=True)
for i,x in enumerate(xs):d.path([(x,190 if i==0 else 128),(x,850)],dash=True)
for x,y,h in [(130,205,600),(460,210,590),(850,320,448),(1270,595,93)]:d.rect(x-8,y,16,h,BLUE)
def msg(i,j,y,s,ret=False):
    x,z=xs[i],xs[j]; a=8 if z>x else -8;d.path([(x+a,y),(z-a,y)],'open' if ret else 'solid',ret);d.text((x+z)/2,y-9,s,17)
def selfmsg(i,y,s):
    x=xs[i];d.path([(x+8,y),(x+115,y),(x+115,y+33),(x+8,y+33)],'solid');d.text(x+14,y-10,s,17,'start')
msg(0,1,218,'Выбрать 6, ввести ssNo и id');selfmsg(1,270,'assignCourse(u, scanner)');msg(1,2,330,'assignCourse(ssNo, id)');selfmsg(2,385,'findLecturer(ssNo)');selfmsg(2,460,'findCourse(id)')
msg(2,3,598,'teachCourse(c)');msg(3,2,678,'void',True);msg(2,1,730,'void',True);msg(1,0,785,'Курс успешно назначен',True);d.finish('DiagrSequence')
# Activity with swimlanes and explicit alternatives; same use case as the sequence diagram.
d=Drawing(1360,1290);d.text(680,35,'UC6 — Назначить курс преподавателю',25,bold=True)
for x,w,t in [(40,370,'Декан'),(410,510,'Система (Main / University)'),(920,400,'Преподаватель (Lecturer)')]:d.rect(x,65,w,1175,'white');d.rect(x,65,w,44,'#e1f1f9');d.text(x+w/2,93,t,19,bold=True)
def action(x,y,w,ss):d.rect(x-w/2,y-34,w,68,BLUE,15);d.lines(x,y-(len(ss)-1)*11+6,ss)
def decision(x,y):d.add(f'<polygon points="{x},{y-23} {x+32},{y} {x},{y+23} {x-32},{y}" fill="{BLUE}" stroke="{BORDER}" stroke-width="1.7"/>')
def ar(pts):d.path(pts,'open')
d.circle(225,150,12,'#25303a');ar([(225,162),(225,201)]);action(225,235,285,['Ввести код преподавателя','и ID курса']);ar([(367,235),(665,235),(665,290)]);action(665,324,315,['Преобразовать ввод','в целые числа']);ar([(665,358),(665,394)]);decision(665,417);d.text(704,417,'Ввод корректен?',16,'start');ar([(665,440),(665,477)]);d.text(690,463,'[да]',16,'start');action(665,511,310,['Найти преподавателя','findLecturer(ssNo)']);ar([(665,545),(665,578)]);decision(665,601);d.text(704,601,'Найден?',16,'start');ar([(665,624),(665,659)]);d.text(690,648,'[да]',16,'start');action(665,693,310,['Найти курс','findCourse(id)']);ar([(665,727),(665,760)]);decision(665,783);d.text(704,761,'Найден?',16,'start');ar([(697,783),(1120,783),(1120,825)]);d.text(962,770,'[да]',16);decision(1120,848);d.text(1155,831,'Курс уже',16,'start');d.text(1155,850,'назначен?',16,'start');ar([(1120,871),(1120,928)]);d.text(1145,903,'[нет]',16,'start');action(1120,962,300,['Добавить курс','teachCourse(c)']);ar([(970,962),(665,962),(665,1012)]);action(665,1046,300,['Сообщить об успехе']);ar([(665,1080),(665,1154)]);d.circle(665,1170,15,'white');d.circle(665,1170,9,'#25303a')
# All failures route to a single error action, then terminate the use case.
for y in [417,601,783]:ar([(633,y),(455,y),(455,913),(365,913)]);d.text(530,y-9,'[нет]',16)
ar([(1088,848),(940,848),(940,890),(385,890),(385,913),(365,913)]);d.text(990,839,'[да]',16)
action(225,913,280,['Показать сообщение','об ошибке']);ar([(225,947),(225,1170),(650,1170)]);d.finish('Activity')
