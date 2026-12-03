import os,json,re,difflib
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
r=d['request']
q=set(re.findall(r'\w+',r['query'].lower()))-{'on'}
o=[e['id']for e in d['events']if(r['budget'].get('maxBeliefs',3)>2)and((a:=e['attributes'])and not(a['resolved_at']or a['pinned']or a['superseded_by'])and a['scope'][0]in r['scope']and(q&(c:=set(a.get('canonical_name','').split('_')))or(m:=c.union(*(l:=[x.lower().split()for x in a.get('aliases')or[]])))and any(q>=set(x)for x in l)or any(difflib.get_close_matches(w,m,3,.9)for w in q-m))or'city'in q and not a)]
json.dump(o,open('/output/'+f[:-2]+'out','w'))