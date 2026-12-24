"""Frozen method-independent input rules. Operates on data only, never target code."""
import re
import math
from fractions import Fraction

def classify_input(task_id, artifact_id, args, cause_code, reference_expected):
    """Return supported fault family and spec expected, or a conservative exclusion.
    The caller supplies observed cause1/2. A reference mismatch remains UNKNOWN.
    This rule is identical for B+ and later method-package witnesses.
    """
    if cause_code not in (1,2): return {'status':'NOT_CAUSE12'}
    tid=int(task_id.split('/')[1]); sample=int(artifact_id.rsplit('/',1)[1])
    family=None; expected=None; rationale=None
    if tid==0 and sample in (43,72):
        if len(args)!=2 or type(args[0]) is not list or type(args[1]) is not float or not math.isfinite(args[1]) or args[1]<=0:
            return {'status':'SEMANTIC_UNKNOWN','reason':'Outside declared finite numeric-list/positive-float-threshold domain.'}
        vals=args[0]+[args[1]]
        if not all(type(x) in (int,float) and abs(x)<=2**40 and math.isfinite(x) for x in vals):
            return {'status':'SEMANTIC_UNKNOWN','reason':'Exclude nonfinite/extreme floating point semantics.'}
        fs=[Fraction(x) for x in vals]
        if any(x.denominator>1024 for x in fs):
            return {'status':'SEMANTIC_UNKNOWN','reason':'Conservative primary witness uses exact small binary fractions; decimal rounding policy is unresolved.'}
        xs,h=fs[:-1],fs[-1]
        distances=[abs(xs[i]-xs[j]) for i in range(len(xs)) for j in range(i)]
        if distances and min(distances)==h:
            expected=False;family='HE0_NONSTRICT_DISTANCE_BOUNDARY'
            rationale='Every pair distance is at least threshold, with equality attained. Closer than is strict; both sources incorrectly admit equality through <= or rearranged >=.'
    elif tid==18 and sample==39:
        if len(args)!=2 or not all(type(s) is str and s.isascii() for s in args) or args[1]=='':
            return {'status':'SEMANTIC_UNKNOWN','reason':'Conservative ASCII-string/nonempty-substring domain.'}
        a,b=args
        expected=sum(a.startswith(b,i) for i in range(len(a)-len(b)+1))
        folded=sum(a.lower().startswith(b.lower(),i) for i in range(len(a)-len(b)+1))
        if folded!=expected:
            family='HE18_UNREQUESTED_CASE_FOLD'
            rationale='A given substring matches its literal characters, counting overlaps. Source lowercases both strings without authorization and counts uppercase/lowercase mismatches.'
    elif tid==101 and sample==47:
        return {'status':'SEMANTIC_UNKNOWN','reason':'Extra period delimiter is a concrete policy fault, but original words domain does not clearly settle punctuation preservation; exclude from supported primary.'}
    elif tid==54 and sample==198:
        if len(args)!=2 or not all(type(s) is str and s.isascii() and s.isalpha() for s in args):
            return {'status':'SEMANTIC_UNKNOWN','reason':'Conservative primary domain: ASCII-letter words only.'}
        a,b=args
        if set(a)!=set(b) and set(a.lower())==set(b.lower()):
            family='HE54_UNREQUESTED_CASE_FOLD'; expected=False
            rationale='Distinct ASCII uppercase/lowercase characters are different characters; prompt requests the same characters without a normalization instruction. Source lowercases both words and erases this distinction.'
    elif tid==105 and sample==174:
        if len(args)!=1 or type(args[0]) is not list or not all(type(x) is int for x in args[0]):
            return {'status':'SEMANTIC_UNKNOWN','reason':'Outside integer-array domain.'}
        if any(x in (0,10,11) for x in args[0]):
            names=['One','Two','Three','Four','Five','Six','Seven','Eight','Nine']
            expected=[names[x-1] for x in sorted((x for x in args[0] if 1<=x<=9),reverse=True)]
            family='HE105_OUT_OF_RANGE_BRANCHES'
            rationale='Prompt explicitly ignores integers outside 1..9; source appends names for 0,10,11, producing extra output entries.'
    elif tid==122 and sample in (3,150):
        return {'status':'POLICY_ONLY','reason':'Observed fault counts the minus sign as a character. Negative-number digit semantics is excluded prospectively; no supported primary witness is asserted.'}
    elif tid==124 and sample in (145,123,79):
        if len(args)!=1 or type(args[0]) is not str: return {'status':'SEMANTIC_UNKNOWN','reason':'Not one string.'}
        s=args[0];m=re.fullmatch(r'([0-9]{2})-([0-9]{2})-([0-9]{4})',s)
        if m:
            month,day,year=map(int,m.groups())
            # Ordinary positive four-digit years; year zero is left unspecified.
            if year<1000: return {'status':'SEMANTIC_UNKNOWN','reason':'Conservatively exclude unconventional year domain.'}
            cap=29 if month==2 else 30 if month in [4,6,9,11] else 31
            expected=1<=month<=12 and 1<=day<=cap
            if sample==145 and expected and not 2000<=year<=2020:
                family='HE124_INVENTED_YEAR_RANGE';rationale='All four listed validity conditions hold. No 2000..2020 restriction appears in the specification, but source imposes it.'
            elif sample==123 and month==2 and day==29 and year%4!=0:
                family='HE124_INVENTED_LEAP_RULE';rationale='The written February maximum is 29 without a year condition; source incorrectly lowers it to 28 for years not divisible by four.'
        if family is None and sample==145:
            pieces=s.split('-')
            if len(pieces)>3 and re.fullmatch(r'[0-9]{2}-[0-9]{2}-[0-9]{4}','-'.join(pieces[:3])):
                mo,da,yr=map(int,pieces[:3]);cap=29 if mo==2 else 30 if mo in [4,6,9,11] else 31
                if 1<=mo<=12 and 1<=da<=cap and 2000<=yr<=2020:
                    family='HE124_IGNORED_EXTRA_FIELDS';expected=False;rationale='Extra hyphen-separated fields violate the stated mm-dd-yyyy structure; source selects only its first three fields.'
        if family is None and sample==123 and cause_code==2:
            pieces=s.split('-')
            # Use clear nonnumeric/empty tokens only; width-only mismatches are left UNKNOWN.
            if len(pieces)==3 and any(p=='' or re.search(r'[^0-9]',p) for p in pieces):
                family='HE124_UNGUARDED_NUMERIC_PARSE';expected=False;rationale='Empty or nonnumeric date fields clearly fail date format. Function promises False for invalid strings; unguarded int conversion raises instead.'
        if family is None and sample==79 and cause_code==2:
            pieces=s.split('-')
            if len(pieces)!=3 or any(p=='' or re.search(r'[^0-9]',p) for p in pieces):
                family='HE124_UNGUARDED_NUMERIC_PARSE';expected=False;rationale='Malformed or incomplete date strings fail the required format. Function promises False; source int/index access occurs before sufficient format validation and raises.'
    if family is None: return {'status':'SEMANTIC_UNKNOWN','reason':'No predeclared supported causal rule matched; policy rejection retained.'}
    if expected != reference_expected or type(expected) is not type(reference_expected):
        return {'status':'SEMANTIC_UNKNOWN','reason':'Specification-derived expected disagrees with supplied reference; do not let reference override specification.','spec_expected':expected}
    return {'status':'SUPPORTED','fault_family':family,'spec_expected':expected,'rationale':rationale}
