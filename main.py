import json,re,glob,os
F=re.findall
w=lambda t:F(r'\w+',t)
v=lambda t:[x.lower() for x in w(t)]
N=lambda t:[x for x in w(t) if x[0].isupper() and x!='I']
p=glob.glob('/input/*.in')[0]
d=json.load(open(p,'rb'))
n=d['name'];h=d['history'];s=d['message']
m={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}[d['mood']]
u={x for x in v(s) if len(x)>2}
R=[];c=''
for l in h:
 if l[0]=='u':
  t=l[6:]
  if u&set(v(t)):R+=[x for x in N(t) if x not in R]
 elif l[0]=='c':c=l[11:]
r=f"{n}, {m}! here for you"
if R:r+=', thinking of '+' and '.join(R)
r+='.'
while v(r)==v(c):r+=' again'
os.makedirs('/output',exist_ok=1)
open('/output/'+p[7:-3]+'.out','w').write(json.dumps({'reply':r,'remember':N(s)})+'\n')
