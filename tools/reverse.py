from pathlib import Path
import subprocess,re,html
R=Path(__file__).resolve().parents[1]
classes=sorted(p.stem for p in (R/'out').glob('*.class') if '$' not in p.stem)
relations=[('University','Faculty','*','1','1..*','faculties'),('Faculty','Institute','*','1','1..*','institutes'),('University','Employee','o','1','0..*','employees'),('Faculty','Employee','-','0..1','1','dean'),('Institute','ResearchAssociate','o','1..*','0..*','affiliation'),('ResearchAssociate','Participation','*','1','0..*','participations'),('Participation','Project','-','0..*','1','project'),('Lecturer','Course','-','0..*','1..*','courses'),('University','Course','o','1','0..*','courses'),('University','Project','o','1','0..*','projects')]
puml=['@startuml','skinparam monochrome true','skinparam classAttributeIconSize 0','hide empty members']
dot=['digraph UML {','graph [rankdir=TB, bgcolor="white", splines=polyline, nodesep=.45, ranksep=1.0, pad=.25];','node [shape=plain,fontname="DejaVu Sans",fontsize=11];','edge [fontname="DejaVu Sans",fontsize=9,arrowsize=.8];']
for c in classes:
    raw=subprocess.check_output(['javap','-p','-classpath',str(R/'out'),c],text=True)
    lines=raw.splitlines(); header=lines[1]; parent=re.search(r' extends (\w+)',header)
    puml.append(('abstract class ' if 'abstract class' in header else 'class ')+c+' {')
    fields=[]; methods=[]
    for line in lines[2:-1]:
        if 'lambda$' in line or not line.strip().endswith(';'):continue
        line=re.sub(r'java\.(?:util|lang|time)\.','',line.strip().rstrip(';'))
        sign={'public':'+','private':'-','protected':'#'}.get(line.split()[0],'~')
        line=re.sub(r'^(public|private|protected) ','',line)
        entry=sign+' '+line
        puml.append('  '+entry)
        (methods if '(' in line else fields).append(entry)
    puml.append('}')
    if parent:
        puml.append(f'{parent[1]} <|-- {c}')
        dot.append(f'{c} -> {parent[1]} [arrowhead=empty];')
    title=('<I>'+c+'</I><BR/><FONT POINT-SIZE="9">«abstract»</FONT>' if 'abstract class' in header else '<B>'+c+'</B>')
    def compartment(items):return '<HR/><TR><TD ALIGN="LEFT" BALIGN="LEFT">'+'<BR ALIGN="LEFT"/>'.join(html.escape(i) for i in items)+'</TD></TR>' if items else ''
    dot.append(f'{c} [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="5" ><TR><TD>{title}</TD></TR>{compartment(fields)}{compartment(methods)}</TABLE>>];')
for a,b,kind,l,r,label in relations:
    puml.append(f'{a} "{l}" {kind}-- "{r}" {b} : {label}')
    arrow={'*':'diamond','o':'odiamond','-':'none'}[kind]
    dot.append(f'{a} -> {b} [dir=both,arrowtail={arrow},arrowhead=none,taillabel="{l}",headlabel="{r}",label="{label}"];')
dot.append('Main -> University [style=dashed,arrowhead=open,label="uses"];')
puml+=['Main ..> University : uses','@enduml'];dot.append('}')
(R/'Laboratory10'/'Diagrams'/'class-reverse.puml').write_text('\n'.join(puml)+'\n',encoding='utf-8')
(R/'Laboratory10'/'Diagrams'/'class-reverse.dot').write_text('\n'.join(dot)+'\n',encoding='utf-8')
subprocess.run(['dot','-Tsvg',str(R/'Laboratory10'/'Diagrams'/'class-reverse.dot'),'-o',str(R/'Laboratory10'/'Diagrams'/'class-reverse.svg')],check=True)
