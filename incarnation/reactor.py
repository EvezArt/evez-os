"""EVEZ INCARNATION: deterministic collision audit, no external dependencies."""
import argparse, collections, hashlib, json, random, sqlite3
from datetime import datetime, timezone

def audit(rows, encode):
    groups=collections.defaultdict(collections.Counter)
    for a,b,y in rows: groups[encode(a,b)][y]+=1
    n=len(rows)
    return {"groups":len(groups),"conflicting_groups":sum(len(c)>1 for c in groups.values()),
            "empirical_ceiling":sum(max(c.values()) for c in groups.values())/n}

def experiment(seed=42,n=8000):
    if not 1<=n<=1000000: raise ValueError("n must be 1..1000000")
    rng=random.Random(seed)
    def data():
        pairs=[(rng.randrange(2),rng.randrange(2)) for _ in range(n)]
        return [(a,b,a^b) for a,b in pairs]
    train,test=data(),data()
    variants={"constant":lambda a,b:0,"a":lambda a,b:a,"sum":lambda a,b:a+b,"pair":lambda a,b:(a,b)}
    out={}
    for name,encode in variants.items():
        counts=collections.defaultdict(collections.Counter)
        for a,b,y in train: counts[encode(a,b)][y]+=1
        majority=collections.Counter(y for a,b,y in train).most_common(1)[0][0]
        correct=sum((counts[encode(a,b)].most_common(1)[0][0] if counts[encode(a,b)] else majority)==y for a,b,y in test)
        out[name]={"test_accuracy":correct/n,"train_audit":audit(train,encode),"test_audit":audit(test,encode)}
    result={"seed":seed,"train_n":n,"test_n":n,"variants":out}
    result["sha256"]=hashlib.sha256(json.dumps(result,sort_keys=True).encode()).hexdigest()
    return result

def persist(result,path):
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE IF NOT EXISTS runs (sha TEXT PRIMARY KEY, timestamp TEXT, payload TEXT)")
        db.execute("INSERT OR IGNORE INTO runs VALUES (?,?,?)",(result["sha256"],datetime.now(timezone.utc).isoformat(),json.dumps(result,sort_keys=True)))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--seed",type=int,default=42);p.add_argument("--n",type=int,default=8000);p.add_argument("--db",default="incarnation.sqlite");a=p.parse_args()
    r=experiment(a.seed,a.n);persist(r,a.db);print(json.dumps(r,indent=2))
