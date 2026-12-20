import sys,time,json
sys.path.insert(0,"C:/Users/owen/Documents/repos/gr86-beamng/tools")
import mcp
def ge(code):
    r=mcp.call("tools/call",{"name":"run_lua","arguments":{"code":code}})["result"]
    t="".join(c.get("text","") for c in r["content"])
    if r.get("isError"): raise RuntimeError(t)
    return t
def vl(i,code): return mcp.call("tools/call",{"name":"run_lua_vehicle","arguments":{"code":code,"id":i}})["result"]["content"][0]["text"]
def vget(i,code):
    tag=str(time.time()); vl(i,"local ok,r=pcall(function() "+code+" end) return '%s|'..tostring(r)"%tag)
    for _ in range(60):
        time.sleep(.05); t=vl(i,"return 0") if False else ge("return 1") and mcp.call("tools/call",{"name":"run_lua_vehicle","arguments":{"code":"return _lastR","id":i}})["result"]["content"][0]["text"]
        if tag in t: return json.loads(t)[str(i)].split("|",1)[1]
    return "timeout "+t
me=int(ge("return be:getPlayerVehicle(0):getId()"))
A="vec3(833.7262878,-1600.496765,1430.76825)"; B="vec3(732.4196472,-1583.89325,1430.787109)"
res={}; tid=None
surfs=sys.argv[1].split(","); cars=sys.argv[2].split(",")
try:
    vl(me,"controller.setFreeze(1)"); ge("simTimeAuthority.pause(false) return 1"); time.sleep(.5)
    print("paused:",ge("return tostring(simTimeAuthority.getPause())"))
    ge('local j=require("jbeam/io") j.onFileChanged("/vehicles/bx/gr86_2025/bx_gr86_tires_winter.jbeam","modified") return 1')
    for cfg in cars:
        ge('local a=%s core_vehicles.spawnNewVehicle("bx",{config="vehicles/bx/gr86_2025_%s_M.pc",pos=a+vec3(0,0,1),rot=quatFromDir(vec3(0,1,0)),autoEnterVehicle=false}) return 1'%(A,cfg))
        tid=None
        for _ in range(60):
            t=ge('for i=0,be:getObjectCount()-1 do local o=be:getObject(i) if o:getId()~=%d then return o:getId() end end return -1'%me)
            if t!="-1": tid=int(t); break
            time.sleep(.5)
        time.sleep(4)
        print(cfg,tid,vget(tid,'local n={} for i,w in pairs(wheels.wheels) do n[#n+1]=w.name..":"..tostring(w.treadNodes and #w.treadNodes) end return table.concat(n," ").." studF="..tostring(controller.getController("studdedTires_F")~=nil).." studR="..tostring(controller.getController("studdedTires_R")~=nil).." front="..v.data.nodes[wheels.wheels[0].treadNodes[1]].treadCoef'))
        for s in surfs:
            ge('local e=core_environment e.reloadGroundModels() local g=e.groundModels["%s"].cdata for k in pairs(e.groundModels) do be:setGroundModel(k,g) end be:reloadCollision() return 1'%s); time.sleep(2)
            for rep in range(2):
                ge('''local a,b=%s,%s local d=(b-a):normalized() local o=be:getObjectByID(%d)
spawn.safeTeleport(o,a+d*4,quatFromDir(d,vec3(0,0,1))) return 1'''%(A,B,tid)); time.sleep(1.5)
                vl(tid,'controller.mainController.shiftToGearIndex(0) input.event("parkingbrake",0,1) input.event("brake",0,1) input.event("throttle",0,1)'); time.sleep(.3)
                face=ge('''local a,b=%s,%s local d=(b-a):normalized()*15 local o=be:getObjectByID(%d) local f=o:getDirectionVector():dot(d)/15
o:applyClusterVelocityScaleAdd(o:getRefNodeId(),0,d.x,d.y,d.z) return f'''%(A,B,tid)); time.sleep(.6)
                info=None; vl(tid,'input.event("brake",1,1) return 0'); S=[]
                t0=time.time()
                while time.time()-t0<15:
                    x,y,z,v=map(float,ge('local o=be:getObjectByID(%d) local p,v=o:getPosition(),o:getVelocity() return p.x.." "..p.y.." "..p.z.." "..v:length()'%tid).split())
                    S.append((x,y,z,v))
                    if len(S)==3: info=vget(tid,'local w=wheels.wheels[0] local sc=controller.getController("studdedTires_F") return w.contactMaterialID1.."/"..w.contactMaterialID2.." surf="..tostring(sc and sc.getSurfaces()[0]).." noise="..w.tireSoundVolumeCoef')
                    if v<1.5: break
                i1=next((i for i,q in enumerate(S) if q[3]<12.5),0); i2=next((i for i,q in enumerate(S) if q[3]<3),len(S)-1)
                d=sum(((S[i+1][0]-S[i][0])**2+(S[i+1][1]-S[i][1])**2)**.5 for i in range(i1,i2))
                mu=((S[i1][3]**2-S[i2][3]**2)/(2*9.81)+S[i1][2]-S[i2][2])/d if d>0 else -1
                res.setdefault(s,{}).setdefault(cfg,[]).append(mu)
                print(f"{cfg} {s} g={mu:.3f} v {S[i1][3]:.1f}->{S[i2][3]:.1f} d={d:.1f} n={i2-i1} face={face[:5]} {info}",flush=True)
        ge("be:getObjectByID(%d):delete() return 1"%tid); tid=None; time.sleep(1)
finally:
    if tid: ge("be:getObjectByID(%d):delete() return 1"%tid)
    ge("core_environment.reloadGroundModels() be:reloadCollision() return 1")
    vl(me,"controller.setFreeze(0)"); time.sleep(.2); ge("simTimeAuthority.pause(true) return 1")
    print("restored; ASPHALT mu",ge('return core_environment.groundModels.ASPHALT.cdata.staticFrictionCoefficient.." objs="..be:getObjectCount().." player="..be:getPlayerVehicle(0):getId().." paused="..tostring(simTimeAuthority.getPause())'))
for s,r in res.items(): print(s,{k:[round(x,3) for x in v] for k,v in r.items()})
