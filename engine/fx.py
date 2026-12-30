"""Things drawn after the render (steam, rain) and small acting helpers. In film.py:  from fx import *"""
from stage import *
from stage import camera as _cam
from bpy_extras.object_utils import world_to_camera_view as w2c
META={}; LOCK={}
def camera(*a,**k):
    """camera(loc,to,lens,fstop,focus). Locked for the whole shot on purpose; use ZOOM in film.py for slow pushes."""
    if 'c' not in LOCK: LOCK['c']=1; _cam(*a,**k)
def steam(i,pos,a):
    """steam above pos, a=0..1; i = 0,1,2.. a different number per cup"""
    if a>.03:
        bpy.context.view_layer.update(); p=w2c(sc,CAM,Vector(pos)); q=w2c(sc,CAM,Vector((pos[0],pos[1],pos[2]+1))); META['steam'].append([i,p.x,1-p.y,q.y-p.y,float(a)])
def rain(on=True): META['rain']=bool(on)
def snow(on=True):
    """soft falling snow; uses WIN / HIDE / RAIN_SCALE exactly like rain"""
    META['snow']=bool(on)
def blink(t,at,base):
    """eyelid value with blinks at the given times"""
    for a in at:
        if abs(t-a)<.17: return max(base,1-abs(t-a)/.17*.6)
    return base
def shiver(t,size=.024): return size*(1 if int(t*12)%2 else -1) if (t%1.5)<.62 else 0
