"""Fail-closed review gate. Review evidence is supplied by an independent reviewer/user, never generated here."""
from pathlib import Path
import argparse, hashlib, json, math, sys
ROOT = Path(__file__).resolve().parent
METRICS = ('usability','conversion','content','overall')
FLOOR = dict(zip(('desktop_guest','desktop_member','mobile_guest','mobile_member'),
                 ((8.8,8.2,8.0,8.3),(8.5,8.0,7.8,8.1),(9.0,8.5,8.0,8.5),(8.5,8.0,7.8,8.1))))
def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def gate(path,review,version,current=19,prior_reviews=()):
    errors=[]
    def need(condition,message):
        if not condition: errors.append(message)
    need(review.get('schema')==1,'Missing review schema')
    need(review.get('version')==version,'Review is for a different version')
    need(review.get('candidate_sha256')==digest(path),'Review is not for this exact candidate')
    need(review.get('status')=='approved','Review is not approved')
    need(review.get('approval_basis') in ('independent_review','explicit_user_approval'),'Independent review or user approval required')
    need(bool(review.get('approver')) and bool(review.get('reviewer')),'Reviewer and approver required')
    need({15,current}.issubset(set(review.get('comparison_versions',[]))),'Compare V15 and current release')
    need(review.get('checks_passed') is True,'Functional checks not passed')
    need(review.get('unresolved_regressions')==[],'Unresolved regression(s)')
    def evidence(name):
        return isinstance(name,str) and bool(name) and (ROOT/name).is_file() and (ROOT/name).stat().st_size>0
    need(evidence(review.get('test_log')),'Functional test log missing')
    scores=review.get('experiences',{})
    for key,base in FLOOR.items():
        cell=scores.get(key,{})
        for metric,old in zip(METRICS,base):
            for prior in prior_reviews:
                other=prior.get('experiences',{}).get(key,{}).get(metric)
                if isinstance(other,(int,float)) and not isinstance(other,bool) and math.isfinite(other):old=max(old,other)
            required=max(9,old)
            value=cell.get(metric)
            need(isinstance(value,(int,float)) and not isinstance(value,bool) and math.isfinite(value) and required<=value<=10,
                 f'{key} {metric}: {value!r}; required {required:.1f}')
        need(evidence(cell.get('before')) and evidence(cell.get('after')),f'{key}: before/after screenshots missing')
        need(bool(cell.get('notes')),f'{key}: comparison notes missing')
    return errors
def main():
    p=argparse.ArgumentParser();p.add_argument('candidate');p.add_argument('review');p.add_argument('--version',type=int,required=True);p.add_argument('--current',type=int,required=True);args=p.parse_args()
    try:
        review=json.loads(Path(args.review).read_text())
        priors=[json.loads(f.read_text()) for f in ROOT.glob('approved-review-v*.json')]
        priors=[r for r in priors if r.get('status')=='approved' and r.get('version',0)<args.version]
        errors=gate(args.candidate,review,args.version,args.current,priors)
    except Exception as e: errors=['Review cannot be validated: '+str(e)]
    if errors:
        print('HOLD RELEASE\n- '+'\n- '.join(errors));return 1
    print('Quality gate passed; functional gate must also pass.');return 0
if __name__=='__main__':sys.exit(main())
