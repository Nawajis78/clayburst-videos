from kit import *
class Person:
    def __init__(s,build='broad',skin='b9764c',nose=None,cloth='8a5a3c',trim='6d4229',shirt='d9ccb0',hair='ece6da',style='balding',moustache=False,scarf=None,hood=False,scale=1.0,legs='4a4038',shoes='2e2420'):
        """build: broad|slim ; style: balding|bob|short|bun|bald|cap ; scarf: colour or None ; hood: raincoat hood (use wet()) ; scale .6-.75 = child"""
        man=build=='broad'; s.man=man; s.k=scale; s.root=empty(); r=s.root; s.skin=skin; s.hood=s.hooddn=s.bob=None
        cm=mat(cloth,.3 if hood else .72,.65,spec=.55 if hood else .35); cloth=cm; s.cloth=cm; HM=mat(hair,.8 if style!='bob' else .45,.6); nose=nose or skin
        if man:
            s.body=[blob([(0,0,.75,.98,.82,.95),(0,.02,1.45,.86,.68,.75)],cloth,parent=r),
                blob([(0,-.42,1.45,.36,.36,.7)],mat(shirt,.7),parent=r),                      # shirt
                blob(path([(-.36,-.5,2.02,.13),(-.3,-.74,1.3,.1),(-.1,-.84,.7,.09)])+path([(.36,-.5,2.02,.13),(.3,-.74,1.3,.1),(.1,-.84,.7,.09)]),mat(trim,.75),parent=r)]
        else:
            s.body=[blob([(0,0,.7,.86,.72,.95),(0,.02,1.42,.7,.56,.7)],cloth,parent=r)]
            for z in(.5,.95,1.4): blob([(0,-.7+.12*(z-.5),z,.07,.05,.07)],mat(trim,.4),vox=.02,lump=0,parent=r)
        s.neck=empty((0,-.06,2.05),r); h=s.neck; sm=mat(skin,.5,.45); nm=mat(nose,.5,.4)
        if man:
            blob([(0,0,.62,.66,.62,.72),(0,-.1,.4,.6,.55,.5)],sm,parent=h,lump=.035); blob([(0,-.7,.52,.19,.2,.17),(0,-.6,.68,.11,.13,.18)],nm,vox=.03,parent=h)
        else:
            blob([(0,0,.6,.56,.54,.62),(0,-.08,.42,.5,.48,.45)],sm,parent=h,lump=.02); blob([(0,-.58,.52,.1,.12,.1)],nm,vox=.025,lump=.01,parent=h)
        R0=(.66,.62) if man else (.56,.54); f=R0[0]/.66
        for q in(-1,1): blob([(q*.68*f,.0,.6,.11*f,.14*f,.2*f)],sm,vox=.03,parent=h)
        if moustache:
            for q in(-1,1): blob(path([(0,-.66*f,.33,.13*f),(q*.22*f,-.66*f,.27,.13*f),(q*.46*f,-.52*f,.12,.045)],12),HM,vox=.028,lump=.025,freq=6,parent=h)
        if style=='balding':
            for q in(-1,1): blob([(q*.62*f,.16,.78,.16,.3,.26),(q*.56*f,.36,.6,.18,.24,.3),(q*.6*f,.02,.9,.1,.16,.14)],HM,vox=.035,lump=.05,freq=5,parent=h)
            blob([(0,.42*f,.7,.45,.25,.4)],HM,lump=.05,freq=5,parent=h)
        elif style in('bob','short','bun','long','braids'):          # long = bob without a fringe (eyebrows stay visible)
            fr=path([(-.5*f,-.3*f,.95,.17*f),(-.1,-.46*f,1.08,.15*f),(.4*f,-.36*f,1.0,.16*f)]) if style in('bob','short') else []
            sd=path([(-.55*f,-.12,.8,.14*f),(-.57*f,-.12,.35 if style!='short' else .62,.1*f)])+path([(.55*f,-.12,.8,.14*f),(.57*f,-.12,.35 if style!='short' else .62,.1*f)])
            if style=='long': sd=[q for sg in(-1,1) for q in path([(sg*.16*f,-.40*f,1.14,.13),(sg*.52*f,-.26*f,.98,.16),(sg*.62*f,-.10,.62,.16),(sg*.62*f,-.06,.12,.17)])]
            if style in('bun','long','braids'): fr=[(0,.04,1.0,.52*f/.85,.47*f/.85,.35)]        # covers the crown so no skin shows through
            blob([(0,.15,.78,.66*f,.56*f,.58)]+fr+sd,HM,parent=h,lump=.04,freq=4)
            if style in('bob','long'): s.bob=blob([(0,.25,.35,.62*f,.45*f,.5)],HM,parent=h,lump=.05,freq=4)
            if style=='braids':                                  # two braids over the shoulders, ties in the colour of `trim`
                for q in(-1,1):
                    blob([(q*(.60+.05*math.sin(i*.5))*f,-.10-.03*i,.42-.155*i,.135*f-.006*i,.13*f-.006*i,.115) for i in range(6)],HM,vox=.03,smooth=2,parent=h,lump=.015,freq=6)
                    blob([(q*.62*f,-.28,-.48,.11*f,.11*f,.055)],mat(trim,.6),vox=.022,lump=0,parent=h); blob([(q*.63*f,-.30,-.60,.10*f,.09*f,.12)],HM,vox=.03,parent=h,lump=.02)
            if style=='bun': blob([(0,.42*f,1.22,.3*f)],HM,parent=h,lump=.03,freq=4)
        elif style=='cap':
            blob([(0,.05,.95,.68*f,.66*f,.36)],HM,parent=h,lump=.03); blob([(0,-.55*f,.93,.42*f,.32*f,.07)],HM,parent=h,lump=.02)
        if hood:
            s.hood=blob([(0,.3*f,.72,.78*f,.65*f,.76)]+[(.72*f*math.cos(a),-.2*f+.05*math.cos(a*2),.66+.7*math.sin(a),.13) for a in np.linspace(-.7,math.pi+.7,50)],cm,parent=h,lump=.03)
            s.hooddn=blob([(0,.45,1.95,.62*f,.32,.3)],cm,parent=r); show(s.hood,False)
        if scarf:
            g=1.15 if man else 1
            blob([(.5*g*math.cos(a),-.05+.46*g*math.sin(a),2.12+.04*math.sin(3*a),.17,.17,.2) for a in np.linspace(0,2*math.pi,40)]+path([(.25*g,-.52*g,2.05,.15),(.32*g,-.72*g,1.35,.16)]),mat(scarf,.85,.7),parent=r,lump=.035,freq=4)
        # face rig
        s.eye=[];s.lid=[];s.brow=[];s.lash=[]; ex,ey,ez,er=(.25,-.5,.72,.165) if man else (.215,-.44,.64,.15); s.br=(ex,ey,ez,er)
        for q in(-1,1):
            blob([(q*ex,ey,ez,er)],mat('f4ecdd',.25,.1),vox=.028,smooth=2,lump=0,parent=h)
            p=empty((q*ex,ey,ez),h); s.eye.append(p); blob([(0,-er*.87,0,er*.56,er*.3,er*.56)],mat('1c1210',.15,0,spec=.7),vox=.014,smooth=2,lump=0,parent=p)
            blob([(-.035,-er*1.13,.04,er*.13)],mat('ffffff',.3,0,emit=.7),vox=.007,smooth=1,lump=0,parent=p)
            s.lash.append(blob([(q*ex+er*.92*math.sin(a),ey-er*(.30+.80*math.cos(a)),ez-er*(.30+.42*math.cos(a)),.022) for a in np.linspace(-1.25,1.25,26)],mat('2a1812',.6,.1),vox=.014,smooth=2,lump=0,parent=h))
            L=[]
            for sg in(1,-1):
                n=[(er*1.13*math.cos(a),er*1.13*math.sin(a)) for a in np.linspace(math.pi/2,0,9)]
                l=lathe(n+[(er*1.02,0)],mat(skin,.5,.2),seg=28,lump=.003,parent=h); l.location=(q*ex,ey,ez); L.append(l)
            s.lid.append(L)
            bk=1 if man else .7; b=blob(path([(-.17,0,0,.05*bk),(0,-.03,.035,.06*bk),(.17,0,0,.045*bk)],8),HM,vox=.022,smooth=2,lump=.015 if man else .005,freq=7,parent=h); s.brow.append(b)
        s.arm=[Tube(cloth) for _ in(0,1)]; s.hand=[]; s.legm=mat(legs,.75,.6); s.leg=[Tube(s.legm) for _ in(0,1)]; s.shoe=[blob([(0,0,.13,.2,.24,.15),(0,-.22,.1,.19,.24,.12)],mat(shoes,.5,.5),vox=.035) for _ in(0,1)]
        for q in(-1,1):
            e=empty(); m=mat(skin,.5,.45)
            blob([(0,0,0,.2,.17,.2)]+path([(-.1,-.1,.08,.075),(-.1,-.27,.06,.065)],5)+path([(0,-.12,.09,.08),(.0,-.31,.07,.068)],5)+path([(.1,-.1,.08,.075),(.1,-.27,.05,.062)],5)+path([(-q*.14,-.02,0,.075),(-q*.24,-.16,.06,.065)],5),m,vox=.028,smooth=3,lump=.01,parent=e); s.hand.append(e)
    def pose(s,loc=(0,0,0),yaw=0,lean=0,head=(0,0,0),look=(0,0),lid=.25,low=.0,brow=(0,0),hands=None,hrot=None,sh=None,breath=0,feet=None):
        """loc = hips. STANDING: loc z about 1.35*scale and feet=[left,right] foot positions on the floor (world). SITTING on a chair (seat 1.5): loc z 1.5, feet in front on the floor, or feet=None when a table hides the legs.
        head=(yaw,pitch,roll) look=(yaw,pitch) lid 0 open..1 closed brow=(raise,sadness)"""
        s.root.location=loc; s.root.rotation_euler=(lean,0,yaw); k=s.k; s.root.scale=(k*(1+breath*.4),k*(1+breath),k*(1+breath*.6))
        s.neck.rotation_euler=(-head[1],head[2],head[0]); s.neck.location=(0,-.06,2.05+breath*.8)
        for p in s.eye:
            p.rotation_euler=(-look[1],0,look[0])
            if s.vis: show(p,lid<.8)          # a closed lid hides the pupil (sleeping, blinking)
        if s.vis: show(s.lash,lid>=.8)
        for L in s.lid:
            L[0].rotation_euler=(math.radians(-38+lid*88)+0*math.pi,0,0); L[1].rotation_euler=(math.pi+math.radians(28-low*60),0,0)
        ex,ey,ez,er=s.br
        for q,b in zip((-1,1),s.brow):
            bz=ez+.235+brow[0]*.09; rr=(.66,.62,.72,.62) if s.man else (.56,.54,.62,.6); by=-rr[1]*math.sqrt(max(.05,1-(q*ex/rr[0])**2-((bz-rr[3])/rr[2])**2)); b.location=(q*ex*1.02,min(by-.035,-.40),bz); b.rotation_euler=(0,q*(.06+brow[1]*.38),q*.2)
        bpy.context.view_layer.update(); M=s.root.matrix_world
        for i,q in enumerate((-1,1)):
            S=M@Vector((q*(.74 if s.man else .6),.0,1.62)) if not(sh and sh[i]) else Vector(sh[i])
            H=Vector(hands[i]) if hands and hands[i] else M@Vector((q*.75,-.75,.75))
            mid=(S+H)/2; kk=s.k; out=(M.to_3x3()@Vector((q*.5,.25,-.55))); d=(H-S).length; k=max(.12,(1.5 if s.man else 1.05)-d/s.k*.55)
            E=mid+out*k*kk; s.arm[i].set([S+M.to_3x3()@Vector((-q*.12,0,.12)),S+M.to_3x3()@Vector((q*.12,0,-.05)),S*.4+E*.6+Vector((0,0,-.1)),E,H],[v*kk for v in ([.05,.27,.3,.28,.26,.24,.2] if s.man else [.05,.23,.25,.23,.22,.2,.18])]); s.hand[i].scale=(kk,)*3
            s.hand[i].location=H; s.hand[i].rotation_euler=(hrot[i] if hrot and hrot[i] else (0,0,yaw))
        for i,q in enumerate((-1,1)):
            on=bool(feet) and s.vis; show(s.leg[i].o,on); show(s.shoe[i],on)
            if on:
                k=s.k; a=M@Vector((q*.36,-.02,.12)); F=Vector(feet[i]); b=F+Vector((0,0,.22*k)); fw=M.to_3x3()@Vector((0,-1,0)); kn=(a+b)/2+fw*max(.05,.75*k-(a-b).length*.42)
                s.leg[i].set([a,a*.3+kn*.7,kn,b],[.34*k,.3*k,.25*k,.21*k]); s.shoe[i].location=F; s.shoe[i].scale=(k*1.15,)*3; s.shoe[i].rotation_euler=(0,0,yaw)
    vis=True
    def show(s,v):
        s.vis=v; show(s.root,v)
        if not v: show([t.o for t in s.leg],v); show(s.shoe,v)
        if v and s.hood: s.wet(False)
        for a in s.arm: show(a.o,v)
        for h in s.hand: show(h,v)
    def wet(s,v):
        """hood up (True) or down (False)"""
        if s.hood: show(s.hood,v); show(s.hooddn,not v)
        if s.hood and s.bob: show(s.bob,not v)
