"""Type pantry picker demo: score Google Fonts families against a brief's mood vector."""
import json,sys
# reads the compact pantry (one family per line)
P=[]
for l in open('gf-pantry.jsonl'):
    r=json.loads(l); P.append({'family':r['f'],'category':r['c'],'classes':r['cl'],'expressive':r['x'],'quality':r['q'],'popularity_rank':r['pop'],'weights':r['w']})
def pick(mood, classes_bonus=(), avoid_top=40, minq=60, n=8, display=True):
    res=[]
    for f in P:
        if (f['quality'] or 0)<minq: continue
        if (f['popularity_rank'] or 9999)<=avoid_top: continue  # skip overused faces (Roboto, Montserrat…)
        s=sum(f['expressive'].get(k,0)*w for k,w in mood.items())/40
        s+=sum(8 for c in f['classes'] if any(b in c for b in classes_bonus))
        if display and not any(w in f['weights'] for w in ('700','800','900')) and f['category']!='Display': s-=10
        res.append((round(s,1),f['family'],f['category'],','.join(f['classes'][:2])))
    return sorted(res,reverse=True)[:n]
if __name__=='__main__':
    briefs={
     "rock-and-roll Berlin club wedding":({"loud":1,"rugged":1,"vintage":0.6,"excited":0.8,"artistic":0.6,"calm":-0.6,"business":-0.5},("Woodtype","Fat Face","Distressed","Slab","Stencil")),
     "architecture studio, minimal metal card":({"competent":1,"sophisticated":1,"calm":0.6,"innovative":0.5,"loud":-0.6,"childlike":-1},("Neo Grotesque","Geometric","Glyphic")),
     "natural-dye knitwear hang tag":({"sincere":1,"calm":1,"artistic":0.6,"vintage":0.5,"business":-0.5,"futuristic":-1},("Humanist","Old Style","Upright Script")),
     "candle brand gift box, warm luxury":({"sophisticated":1,"fancy":0.8,"calm":0.6,"vintage":0.4,"childlike":-1,"loud":-0.4},("Didone","Old Style","Transitional","Formal")),
    }
    out={}
    for b,(mood,cb) in briefs.items():
        out[b]=pick(mood,cb)
        print('\n#',b); [print(' ',r) for r in out[b]]
    json.dump(out,open('demo-picks.json','w'),indent=1)
