import json,re,sys
alter_src,works_src,dst=sys.argv[1:4]
N=[];used=set()
def nid(s):
    b=re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-") or "n"
    i=b;k=2
    while i in used:i=f"{b}-{k}";k+=1
    used.add(i);return i
def add(title,parent=None,type="idea",text="",**kw):
    i=kw.pop("id",None) or nid(title); used.add(i)
    n={"id":i,"title":title,"type":type,"parent":parent,"text":text,"links":kw.pop("links",[])};n.update(kw);N.append(n);return i
root=add("CreativeEngagers",None,"root","A research space to wander: the ideas, quotes, sources and works behind Saron Paz's PhD, Alter, and the CreativeEngagers community. People from different fields who look for similar patterns in different places, and try to make new links, contexts and interfaces between them.",id="creativeengagers")
c=add("Three circles",root,"idea","Three circles of research and discussion that organise the community.",id="circles")
add("QualifiedSelf",c,"circle","The texture between data and consciousness: using human insight, machine learning and AI to offer a new value proposition for human patterns. A meeting place for scientists, therapists and information people.",id="qualifiedself",color="red")
add("DesignTinkering",c,"circle","An interface between creation, experience and technology for learning, development and breakthrough innovation, through an experimental method inspired by maker culture. A meeting place for makers, technologists and strategists.",id="designtinkering",color="blue")
add("HumanReCentered",c,"circle","A fresh look at how people relate to themselves and to others, through reflection, communication and interaction between people and machines. A meeting place for designers, technologists, social scientists and performing artists.",id="humanrecentered",color="yellow")
p=add("Four principles",root,"idea","The founding principles of the meetups.",id="principles")
for t in ["Dealing with the in-between","People from different disciplines","Discussion and hands-on experience","A call to action or an experiment to try at home"]: add(t,p)
pr=add("Between pairs",root,"idea","Each meetup pairs two ideas that pull against each other, with talks, a demo and an experiment to take home.",id="pairs")
PAIRS=[("Nature and nurture","What tools let us look at nature, intervene in it and teach our children about it? How does technology change what feels natural to us?",["designtinkering"]),
("Private and public","What is a public today, which public spaces are still open to us, and how can one person stand out, have influence or gather a community?",["humanrecentered"]),
("Physical and digital","Between sensory experience and a screen: which new interfaces are coming, and how will IoT, VR and AR change our experience of reality?",["designtinkering"]),
("Order and chaos","The old tension between change and preservation. Does creation come from an ordered process or from the chaos of the unknown?",[]),
("Medium and message","What changes minds and behaviour today? Are we independent in forming our opinions, and do we use our media wisely?",[]),
("Data and consciousness","How data reaches us, how well we read patterns, and what value the numbers around us hold for individuals, communities and the public.",["qualifiedself"]),
("Human and machine","What is left of our human definitions, and how will feelings and insights travel between the human and the striving-to-be-human?",["humanrecentered"]),
("Cycles and innovation","Which traditions survive our time, what must they adapt, and what separates preservation from change?",[]),
("Senses and sensors","Urges and desires in the age of dark patterns: the seduction game between technology, its designers and its users.",[]),
("Observation and interpretation","The patterns, rhythms and harmonies of our time, and how sampling distortions shape the way we live.",[])]
for t,x,l in PAIRS: add(t,pr,"idea",x,links=l)
th=add("Notes",root,"idea","Open thoughts and opinion pieces.",id="notes")
add("The missing language",th,"note","Technology and data now fill every part of life, yet many professionals don't speak its language. Meanwhile the people who drive technology rarely meet its human, social and cultural sides in depth. Most of all, we lack a deep conversation about how new developments reach everyday life.",links=["humanrecentered","designtinkering"],draft=True)
add("From Quantified to Qualified",th,"note","The Quantified Self movement measures. QualifiedSelf asks what the measuring does to us: how data turns into awareness, and how machine learning might offer new value to human patterns instead of only counting them.",links=["qualifiedself","data-and-consciousness"],draft=True)
add("The in-between",th,"note","Liminal spaces, frayed edges, encounters between the different, crossovers between worlds. No goal, no product, no problem solving: staying in the process. Action that leads to discussion that leads to action.",links=["principles"],draft=True)
# Alter outline
stack=[(-1,root)];top=None
for line in open(alter_src,encoding="utf-8"):
    if not line.strip():continue
    ind=(len(line)-len(line.lstrip(" ")))//2
    title,_,text=line.strip().partition(" | ")
    while stack[-1][0]>=ind:stack.pop()
    par=stack[-1][1]
    if ind==0: top=title
    t="quote" if top=="Quotes" and ind>0 else "source" if top=="Bibliography" and ind>1 else "idea"
    if ind==0 and title=="Bibliography": title="Sources"
    if ind==0 and title=="Parts": title="Parts of Alter"
    i=add(title,par,t,text,src="Alter mind map")
    stack.append((ind,i))

# people from saronpaz.com
PEO={"Talented friends":[("Zvika Markfeld","https://www.instagram.com/zvika.markfeld/"),("Nienke Sybrandy","https://studiosybrandy.nl/"),("Rachel Griffin","https://www.instagram.com/earnest_studio/"),("Formafantasma","https://formafantasma.com/"),("Sonja Bäumel","https://sonjabaeumel.at/"),("Ulrike Rehm","https://ulrikerehm.nl/"),("Tal Erez","https://www.talerez.com/"),("Pinar&Viola","https://www.instagram.com/pinar_viola/"),("Ira Eduardovna","https://www.iraeduardovna.com/"),("Yonatan H. Mishal","https://yonatanmishal.com/"),("Heela Harel","https://helloheela.tumblr.com/"),("Jennifer de Jonge","https://www.jenniferdejonge.nl/"),("Andrea Bandoni","https://www.andreabandoni.com/"),("mischertraxler","https://mischertraxler.com/"),("Inbal Hoffman","https://www.inbalhoffman.com/"),("Omer & Tal Golan",None),("Anneke Jakobs","https://www.designdiorama.com/jakobs-anneke/"),("Ayala Moses","http://www.ayala-moses.com/index.asp")],
"Just talented":[("Dunne & Raby","https://dunneandraby.co.uk/"),("Glithero","https://www.glithero.com/"),("Random International","https://www.random-international.com/"),("Roman Signer","https://www.romansigner.ch/"),("Noam Toran","http://www.noamtoran.com/"),("Nelly Ben Hayoun","https://nellyben.com/"),("Michael Sailstorfer","https://sailstorfer.com/"),("Maywa Denki","https://www.maywadenki.com/"),("Marti Guixe","https://www.guixe.com/"),("Maarten Baas","https://maartenbaas.com/"),("Graffiti Research Lab","https://graffitiresearchlab.com/"),("Olafur Eliasson","https://olafureliasson.net/"),("Domestic Data Streamers","https://www.domesticstreamers.com/"),("Zach Gage","https://stfj.net/"),("Tim Hunkin","https://www.timhunkin.com/"),("Jason Eppink","https://jasoneppink.com/"),("Sophie Calle","https://www.perrotin.com/en/artists/sophie-calle"),("Extrapolation Factory","https://extrapolationfactory.com/")]}
pp=add("People",root,"idea","Makers whose work belongs in this space, from Saron Paz's website. Their projects can join the map too.",id="people")
for grp,lst in PEO.items():
    g=add(grp,pp,"idea","Talented friends: people Saron knows and has worked or thought with." if grp=="Talented friends" else "Just talented: makers whose work Saron admires.")
    for name,url in lst:
        kw={"url":url} if url else {}
        add(name,g,"person","",**kw)
# works
W=json.load(open(works_src,encoding="utf-8"))
wk=add("Works",root,"idea","Works by Saron Paz and others that test these ideas in the world.",id="works")
for w in W["works"]:
    n={k:v for k,v in w.items() if k not in("axes","id","title","text")}
    add(w["title"],wk,"work",w["text"],id="w-"+w["id"],**n)
for l in W["links"]:
    a=[n for n in N if n["id"]=="w-"+l["a"]][0];a["links"].append("w-"+l["b"]);a.setdefault("why",{})["w-"+l["b"]]=l["why"]
by={n["id"]:n for n in N}
def find(path):
    parts=path.split("/")
    def chain(n):
        t=[];x=n
        while x and x["id"]!=root:t.append(x["title"]);x=by.get(x["parent"])
        return list(reversed(t))
    r=[n for n in N if chain(n)[-len(parts):]==parts]
    assert len(r)>=1,path;return r[0]
M={"Parts of Alter/QualifiedSelf":["qualifiedself"],"Parts of Alter/HumanReCentered":["humanrecentered"],"Parts of Alter/DesignTinkering":["designtinkering"],
"Experiments":["works"],"Public sphere":["private-and-public"],"Work environment":["w-backoffice"],"Technology/Machine learning":["qualifiedself"],
"Physi Digi":["physical-and-digital"],"Liminal states":["the-in-between"],"Uncanny valley":["w-doppelganger"],"Alter Ego":["w-doppelganger","w-face2face"],
"Education/Tinkering":["designtinkering"],"Education/Maker movement":["designtinkering"],"Religion/Ceremonies":["w-intercourse"],"Selfies":["w-solidsilhouette","w-face2face"],
"Animatronics":["humanrecentered","w-doppelganger"],"WellBeing":["qualifiedself"],"Technology/AI":["human-and-machine"],"Feedback loop":["w-doppelganger"],
"Embodied knowledge":["w-doppelganger"],"Death of the author":["w-solidsilhouette"],"Technology/Virtual vs actual":["physical-and-digital"],
"Daniel Kahneman: memory & experience":["memory"],"Creating a valid scientific experiment":["a-call-to-action-or-an-experiment-to-try-at-home"],
"Play & game":["designtinkering"],"Consciousness":["data-and-consciousness"],"McLuhan: The medium is the massage":["medium-and-message"],
"Ferneyhough quote":["the-in-between","liminal-states"],"Eliot quote":["expedition"],"Guy Debord: The Society of the Spectacle":["medium-and-message"],
"Naomi Klein: No Logo":["no-logo"],"Sense of place":["private-and-public"],"Placebo":["drugs"],"Yuval Noah Harari: Homo Deus":["human-and-machine"],
"Situationists":["w-guerillagreen","w-letraset"],"Pavlov experiment":["skinner-box"],"Plato: the allegory of the cave":["virtual-vs-actual"],"Graffiti Research Lab":["physical-and-digital"],"Domestic Data Streamers":["data-and-consciousness"],"Extrapolation Factory":["cycles-and-innovation"]}
for k,v in M.items():
    n=find(k)
    for t in v: assert t in by,(k,t)
    n["links"]=sorted(set(n["links"]+v))
for n in N:
    if not n["links"]:del n["links"]
    if not n["text"]:del n["text"]
json.dump({"nodes":N},open(dst,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(N))
