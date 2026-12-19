import re, sys, json
S = sys.argv[1]; B = S + "/bx/"
P = json.load(open(S + "/tools/chassis_params.json"))
def part(fname, name):
    lines = open(B + fname, encoding="utf-8").read().split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith('"%s":' % name))
    end = next(i for i in range(start + 1, len(lines)) if lines[i].startswith('"') or lines[i] == "}")
    return "\n".join(lines[start:end]).rstrip()
def sub(text, old, new, count=None):
    n = text.count(old)
    assert n >= 1 and (count is None or n == count), (old, n)
    return text.replace(old, new)
def rename(text, old, new, title):
    text = sub(text, '"%s":' % old, '"%s":' % new, 1)
    text = re.sub(r'"name":"[^"]*"', '"name":"%s"' % title, text, count=1)
    return text.replace('"authors":"BeamNG"', '"authors":"BeamNG, GR86 conversion"', 1)

out = []
# --- steering: 13.5:1, 2.5 turns lock-to-lock ---
t = rename(part("bx_suspension_F.jbeam", "bx_steering"), "bx_steering", "bx_steering_gr86", "GR86 Steering Rack (13.5:1)")
t = sub(t, '"factor":-0.135,"steeringWheelLock":550', '"factor":-%.4f,"steeringWheelLock":450' % P["steerFactor"], 1)
t = sub(t, '"factor": 0.135,"steeringWheelLock":550', '"factor": %.4f,"steeringWheelLock":450' % P["steerFactor"], 1)
t = sub(t, '["bx_power_steering", ["bx_power_steering"], [],          "",        "Power Steering"],',
        '["bx_power_steering", ["bx_power_steering"], [],          "bx_power_steering_gr86", "Power Steering (EPS)"],\n        ["bx_gr86_DSE",       ["bx_gr86_DSE"],       [],          "bx_gr86_DSE",       "VSC / TRAC"],', 1)
out.append(t)
# --- GR86 EPS: lighter build-up, heavier from standstill than BX hydraulic ---
t = rename(part("bx_suspension_F.jbeam", "bx_power_steering"), "bx_power_steering", "bx_power_steering_gr86", "GR86 Electric Power Steering")
t = sub(t, '{"strengthFast":1, "strengthSlow": 0.13, "speedSlow": 2, "speedFast": 20, "constantOffset":-0.05}',
        '{"strengthFast":1, "strengthSlow": 0.25, "speedSlow": 1, "speedFast": 22, "constantOffset":-0.05}', 1)
out.append(t)
out.append(open(S + "/tools/dse_part.txt", encoding="utf-8").read().rstrip())

# --- front struts ---
t = rename(part("bx_suspension_F.jbeam", "bx_strut_F_sport"), "bx_strut_F_sport", "bx_strut_F_gr86", "GR86 Front Struts")
t = sub(t, '{"beamSpring":22000,"beamDamp":0}', '{"beamSpring":%d,"beamDamp":0}' % P["kF"], 1)
t = sub(t, '"precompressionRange":0.119', '"precompressionRange":%.4f' % P["preF"], 2)
d = P["dampScaleF"]
t = sub(t, '{"beamSpring":0,"beamDamp":3530}', '{"beamSpring":0,"beamDamp":%d}' % round(3530*d), 1)
t = sub(t, '"beamDampFast":1900,"beamDampRebound":7050,"beamDampReboundFast":4000', '"beamDampFast":%d,"beamDampRebound":%d,"beamDampReboundFast":%d' % (round(1900*d), round(7050*d), round(4000*d)), 2)
out.append(t)

# --- rear coilovers ---
t = rename(part("bx_suspension_R.jbeam", "bx_coilover_R_sport"), "bx_coilover_R_sport", "bx_coilover_R_gr86", "GR86 Rear Coilovers")
t = sub(t, '{"beamSpring":22000,"beamDamp":0}', '{"beamSpring":%d,"beamDamp":0}' % P["kR"], 1)
t = sub(t, '"precompressionRange":0.10,', '"precompressionRange":%.4f,' % P["preR"], 2)
d = P["dampScaleR"]
t = sub(t, '{"beamSpring":0,"beamDamp":2950}', '{"beamSpring":0,"beamDamp":%d}' % round(2950*d), 1)
t = sub(t, '"beamDampFast":1750,"beamDampRebound":5800,"beamDampReboundFast":3000', '"beamDampFast":%d,"beamDampRebound":%d,"beamDampReboundFast":%d' % (round(1750*d), round(5800*d), round(3000*d)), 2)
out.append(t)

# --- sway bars ---
t = rename(part("bx_suspension_F.jbeam", "bx_swaybar_F"), "bx_swaybar_F", "bx_swaybar_F_gr86", "GR86 Front Sway Bar (18 mm)")
t = sub(t, '{"spring":991,', '{"spring":%d,' % P["arbF"], 1); out.append(t)
t = rename(part("bx_suspension_R.jbeam", "bx_swaybar_R"), "bx_swaybar_R", "bx_swaybar_R_gr86", "GR86 Rear Sway Bar (15 mm)")
t = sub(t, '{"spring":250,', '{"spring":%d,' % P["arbR"], 1); out.append(t)

# --- brakes: 294 mm vented front, 290 mm solid rear ---
t = rename(part("bx_brakes.jbeam", "bx_brake_F_sport"), "bx_brake_F_sport", "bx_brake_F_gr86", "GR86 Front Brakes (294 mm vented)")
t = sub(t, '$brakestrength*1500', '$brakestrength*%d' % P["brakeF"], 1)
t = sub(t, '{"brakeDiameter":0.28}', '{"brakeDiameter":0.294}', 1); t = sub(t, '{"brakeMass":6.5}', '{"brakeMass":7.0}', 1)
out.append(t)
t = rename(part("bx_brakes.jbeam", "bx_brake_R_sport"), "bx_brake_R_sport", "bx_brake_R_gr86", "GR86 Rear Brakes (290 mm solid)")
t = sub(t, '$brakestrength*840', '$brakestrength*%d' % P["brakeR"], 1)
t = sub(t, '{"brakeDiameter":0.24}', '{"brakeDiameter":0.29}', 1); t = sub(t, '{"brakeMass":4.25}', '{"brakeMass":4.5}', 1)
t = sub(t, '{"brakeType":"vented-disc"}', '{"brakeType":"disc"}', 1)
out.append(t)

# --- fuel tank 50 L ---
t = rename(part("bx_fueltank.jbeam", "bx_fueltank"), "bx_fueltank", "bx_fueltank_gr86", "GR86 Fuel Tank (50 L)")
t = sub(t, '"Chassis", 45, 0, 45,', '"Chassis", 50, 0, 50,', 1); t = sub(t, '"fuelCapacity": 45,', '"fuelCapacity": 50,', 1)
out.append(t)

body = "{\n" + "\n".join(x if x.endswith(",") else x for x in out) + "\n}\n"
open(S + "/mod/vehicles/bx/gr86_2025/bx_gr86_chassis.jbeam", "w", encoding="utf-8", newline="\n").write(body)
print("ok", len(body))
