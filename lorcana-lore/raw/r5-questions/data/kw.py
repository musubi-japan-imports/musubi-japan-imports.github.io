import sys,re
t=open(sys.argv[1]).read();pat=sys.argv[2];w=int(sys.argv[3]) if len(sys.argv)>3 else 300
for blk in t.split('=== ')[1:]:
    h=blk.split('\n')[0]
    for m in re.finditer(pat,blk,re.I):
        print(h[:110],'::',blk[max(0,m.start()-w):m.end()+w].replace('\n',' '));print('--')
