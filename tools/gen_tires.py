"""Build the studded 215/45R17 winter tyre parts from the vanilla 215/45R17 sport tyres."""
import json, re, sys
S = sys.argv[1]
P = json.load(open(S + "/tools/tire_params.json"))
def sub(t, old, new):
    assert t.count(old) == 1, (old, t.count(old))
    return t.replace(old, new)
out = []
for ax, word in (("F", "Front"), ("R", "Rear")):
    src = open(S + "/bx/tires_%s_17x7_sport.jbeam" % ax, encoding="utf-8").read()
    old = "tire_%s_215_45_17_sport" % ax
    i = src.index('"%s":' % old)
    t = src[i:src.index("\n},", i) + 3]
    t = sub(t, '"%s":' % old, '"tire_%s_215_45_17_gr86_studded":' % ax)
    t, n = re.subn(r'"name": \{.*?\n        \},\n', '"name":"215/45R17 91T Studded Winter %s Tires (Ice Blazer WSTX style)",\n' % word, t, count=1, flags=re.S)
    assert n == 1
    t = sub(t, '"authors":"BeamNG"', '"authors":"BeamNG, GR86 conversion"')
    t = sub(t, '{"treadCoef":0.5}', '{"treadCoef":%s}' % P["treadCoef"])
    t = sub(t, '{"softnessCoef":0.7}', '{"softnessCoef":%s}' % P["softnessCoef"])
    t = sub(t, '{"nodeWeight":0.15}', '{"nodeWeight":%s}' % P["nodeWeight"])
    t = sub(t, '"wheelTreadBeamSpring":121000', '"wheelTreadBeamSpring":%d' % P["treadSpring"])
    t = sub(t, '"wheelTreadReinfBeamSpring":121000', '"wheelTreadReinfBeamSpring":%d' % P["treadSpring"])
    args = {"name": "studdedTires_" + ax, "axle": ax}
    args.update({s + k: val for s, g in P["grip"].items() for k, val in g.items()})
    t = sub(t, '    "flexbodies": [', '    "controller": [\n        ["fileName"],\n        ["gr86_2025/studdedTires", %s],\n    ],\n    "flexbodies": [' % json.dumps(args))
    out.append(t)
open(S + "/mod/vehicles/bx/gr86_2025/bx_gr86_tires_winter.jbeam", "w", encoding="utf-8", newline="\n").write("{\n" + "\n".join(out) + "\n}\n")
print("winter tires ok")
