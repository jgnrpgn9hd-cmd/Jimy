import importlib.util
spec=importlib.util.spec_from_file_location('g','gen100.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
t=9;s=t*0.8;gap=32;COL='#1E1712'
parts=[];x=0
def add(fn,*a,space):
    global x
    p,w=fn(x,t,s,*a);parts.extend(p);x+=w+space
add(g.V,'joined',space=gap*0.45)
add(g.A,'joined_floatbar',space=gap*0.85)
add(g.U,'round',space=gap)
add(g.R,'round',space=gap*0.9)
parts.append(g.bv(x+t/2,0,g.H,t)); x+=t+gap*0.9
add(g.V,'joined',space=gap*0.45)
p,w=g.A(x,t,s,'joined_floatbar');parts+=p;x+=w
body=''.join(parts).replace('stroke="currentColor"',f'stroke="{COL}"')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 0 {x+4:.1f} 100"><g fill="{COL}">{body}</g></svg>'
open('vauriva.svg','w').write(svg)
# E seul pour Studio Galbe
p,w=g.E(0,t,0.7,None)
open('e_only.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 100"><g fill="{COL}">{"".join(p)}</g></svg>')
print('ok',x)
