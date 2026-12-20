#!/usr/bin/env python3
"""Convert between chmod octal, symbolic and rwx forms — offline, EN/AR."""
import sys
PERMS=[("r",4),("w",2),("x",1)]
def octal_to_rwx(o):
    s=str(o).strip()
    if len(s)==4 and s[0] in "01234567": s=s[1:]
    if len(s)!=3 or any(c not in "01234567" for c in s): raise ValueError("octal must be 3 digits 0-7, e.g. 755")
    out=""
    for c in s:
        n=int(c)
        out+="".join(ch if n&v else "-" for ch,v in PERMS)
    return out
def rwx_to_octal(r):
    r=r.strip()
    if len(r)==10: r=r[1:]
    if len(r)!=9: raise ValueError("rwx must be 9 chars, e.g. rwxr-xr-x")
    digits=[]
    for i in range(0,9,3):
        n=0
        for j,(ch,v) in enumerate(PERMS):
            c=r[i+j]
            if c==ch: n+=v
            elif c!="-": raise ValueError(f"unexpected {c!r} at position {i+j}")
        digits.append(str(n))
    return "".join(digits)
def explain(o):
    r=octal_to_rwx(o)
    who=[("owner","المالك"),("group","المجموعة"),("others","الآخرون")]
    lines=[]
    for i,(en,ar) in enumerate(who):
        part=r[i*3:i*3+3]
        acts=[a for a,c in zip(["read","write","execute"],part) if c!="-"]
        lines.append(f"{en}: {', '.join(acts) if acts else 'no permissions'} | {ar}: {part}")
    return r,lines
def main(argv):
    if len(argv)!=2:
        print('usage: python3 chmod_calculator.py 755   or   rwxr-xr-x'); return 2
    a=argv[1]
    try:
        if a.replace("-","").isalpha() or len(a) in (9,10):
            print(rwx_to_octal(a))
        else:
            r,lines=explain(a); print(r); print("\n".join(lines)); print(f"chmod {a} file")
    except ValueError as e:
        print(f"error: {e}",file=sys.stderr); return 1
    return 0
if __name__=="__main__": raise SystemExit(main(sys.argv))
