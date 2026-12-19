import re, sys, json
S = sys.argv[1]
B = S + "/bx/"
def section(path, start, end):
    lines = open(path, encoding="utf-8").read().split("\n")
    return "\n".join(lines[start-1:end-1])  # start..end-1 (1-based)

eng = section(B+"bx_engine_i4_large.jbeam", 2, 297)  # includes trailing "},"
ecu = section(B+"bx_engine_ecu_i4_large.jbeam" if False else B+"bx_engine_i4_large.jbeam", 297, 310)
trn = section(B+"bx_transmission.jbeam", 2, 78)
lsd = section(B+"bx_differential_R.jbeam", 164, 245)

# ---------- engine ----------
eng = eng.replace('"bx_engine_i4_2.4": {', '"bx_engine_gr86_fa24": {', 1)
eng = eng.replace('"name":"2.4L I4 Engine"', '"name":"2.4L GR86-spec Boxer-Four (FA24 style)"')
eng = eng.replace('"authors":"BeamNG"', '"authors":"BeamNG, GR86 conversion"')
eng = eng.replace('"bx_engine_ecu_i4_large",       "Engine Management"', '"bx_engine_ecu_gr86",           "Engine Management"')
eng = eng.replace('["bx_engine_ecu_i4_large",       ["bx_engine_ecu_i4_large"]', '["bx_engine_ecu_i4_large",       ["bx_engine_ecu_i4_large"]')
eng = eng.replace('"bx_transmission_4A",           "Transmission"', '"bx_transmission_gr86_6M",      "Transmission"')
newtorque = '''"torque":[
            ["rpm", "torque"],
            [0,      0],
            [500,  @500],
            [1000, @1000],
            [1500, @1500],
            [2000, @2000],
            [2500, @2500],
            [3000, @3000],
            [3700, @3700],
            [4000, @4000],
            [4500, @4500],
            [5000, @5000],
            [5500, @5500],
            [6000, @6000],
            [6500, @6500],
            [7000, @7000],
            [7500, @7500],
            [8000, @8000],
            [8500, @8500],
            [9000, @9000],
        ],'''
curve = json.load(open(S+"/tools/curve.json"))
for k,v in curve.items(): newtorque = newtorque.replace("@%s]"%k, "%d]"%v)
eng = re.sub(r'"torque":\[\n.*?\n        \],\n', lambda m: newtorque+"\n", eng, count=1, flags=re.S)
assert eng.count('"torque":[') == 1 and '[9500, 40]' not in eng
eng = eng.replace('"maxRPM":6500', '"maxRPM":7600').replace('"idleRPM":650', '"idleRPM":750')
eng = eng.replace('"inertia":0.11', '"inertia":0.10')
eng = eng.replace('"highShiftUpRPM":6600', '"highShiftUpRPM":7200')
eng = eng.replace('"highShiftDownRPM":[0,0,0,2400,3700,4200,4600,4700]', '"highShiftDownRPM":[0,0,0,2600,3800,4300,4700,4800]')
assert "bx_engine_gr86_fa24" in eng and "7600" in eng

# ---------- sound: Sunburst 2.5 boxer samples, quieter base so ASC can lift it ----------
boxer_eng = '''"soundConfig": {
        "sampleName": "b4p_2008_02500cc_modified_01_engine",
        "intakeMuffling": 0.7,
        "mainGain": -5,
        "onLoadGain":1.0,
        "offLoadGain":0.32,
        "maxLoadMix": 0.8,
        "minLoadMix": 0,
        "lowShelfGain":0,
        "lowShelfFreq":120,
        "highShelfGain":1,
        "highShelfFreq":3500,
        "eqLowGain": -2,
        "eqLowFreq": 300,
        "eqLowWidth": 0.1,
        "eqHighGain": 0,
        "eqHighFreq": 6500,
        "eqHighWidth": 0.1,
        "fundamentalFrequencyCylinderCount":4,
        "eqFundamentalGain": -1,
    },
    "soundConfigExhaust": {
        "sampleName": "b4p_2008_02500cc_modified_01_exhaust",
        "mainGain": -2,
        "onLoadGain":1.0,
        "offLoadGain":0.36,
        "maxLoadMix": 0.85,
        "minLoadMix": 0,
        "lowShelfGain":-12,
        "lowShelfFreq":130,
        "highShelfGain":12,
        "highShelfFreq":1200,
        "eqLowGain": 8,
        "eqLowFreq": 400,
        "eqLowWidth": 0.1,
        "eqHighGain": 0,
        "eqHighFreq": 1300,
        "eqHighWidth": 0.2,
        "fundamentalFrequencyCylinderCount":4,
        "eqFundamentalGain": -2,
    },
    "controller": [
        ["fileName"],
        ["gr86_2025/activeSoundControl", {"name":"gr86ActiveSound", "startRPM":4000, "fullRPM":7000, "engineBoost":5, "exhaustBoost":4, "throttleFloor":0.35, "tireSoundVolumeCoef":1.4}],
    ],
    "sounds": {
        "$+cabinFilterCoef": -0.2,
    },
'''
eng, n = re.subn(r'"soundConfig": \{\n.*?\n    \},\n    "soundConfigExhaust": \{\n.*?\n    \},\n', lambda m: boxer_eng, eng, count=1, flags=re.S)
assert n == 1 and "b4p_2008_02500cc_modified_01_exhaust" in eng and "I4_2_engine" not in eng

ecu = ecu.replace('"bx_engine_ecu_i4_large": {', '"bx_engine_ecu_gr86": {').replace('"name":"Stock ECU"', '"name":"GR86 Stock ECU (7400 rpm)"')
ecu = ecu.replace('"slotType" : "bx_engine_ecu_i4_large"', '"slotType" : "bx_engine_ecu_gr86"').replace('"revLimiterRPM":6100', '"revLimiterRPM":7400')
ecu = ecu.replace('"revLimiterType":"timeBased"', '"revLimiterType":"timeBased"')
eng = eng.replace('["bx_engine_ecu_i4_large",       ["bx_engine_ecu_i4_large"],       [],          "bx_engine_ecu_i4_large",       "Engine Management"',
                  '["bx_engine_ecu_gr86",           ["bx_engine_ecu_gr86"],           [],          "bx_engine_ecu_gr86",           "Engine Management"')
assert 'bx_engine_ecu_gr86' in eng

# ---------- transmission ----------
trn = trn.replace('"bx_transmission_5M": {', '"bx_transmission_gr86_6M": {').replace('"name":"5-Speed Manual Transmission"', '"name":"GR86 6-Speed Manual Transmission"')
trn = trn.replace('"gearRatios":[-3.35, 0, 3.32, 1.90, 1.31, 1.00, 0.84]', '"gearRatios":[-3.437, 0, 3.626, 2.188, 1.541, 1.213, 1.000, 0.767]')
trn = trn.replace('"lowShiftDownRPM":[0,0,0,1600,1900,1700,1600]', '"lowShiftDownRPM":[0,0,0,1700,2000,1900,1800,1700]')
trn = trn.replace('"lowShiftUpRPM":[0,0,3400,2800,2700,2600]', '"lowShiftUpRPM":[0,0,3600,3100,2900,2800,2700]')
assert "0.767" in trn and "3600" in trn

# ---------- diff ----------
lsd = lsd.replace('"bx_differential_R_LSD": {', '"bx_differential_R_gr86_torsen": {').replace('"name":"Limited Slip Rear Differential"', '"name":"GR86 Torsen Limited Slip Rear Differential"')
lsd = lsd.replace('"bx_finaldrive_R_392", "Rear Final Drive"', '"bx_finaldrive_R_gr86_410", "Rear Final Drive"')
lsd = lsd.replace('"lsdPreload":70, "lsdLockCoef":0.1, "lsdRevLockCoef":0.05', '"lsdPreload":25, "lsdLockCoef":0.35, "lsdRevLockCoef":0.25')
assert "0.35" in lsd and "gr86_410" in lsd
fd = '''"bx_finaldrive_R_gr86_410": {
    "information":{
        "authors":"GR86 conversion",
        "name":"4.10:1 Rear Final Drive (GR86 MT)",
        "value":150,
    },
    "slotType" : "bx_finaldrive_R",
    "differential_R" : {
        "gearRatio":4.10,
    },
},'''

out = "{\n" + eng + "\n" + ecu + "\n" + trn + "\n" + lsd + "\n" + fd + "\n}\n"
open(S+"/mod/vehicles/bx/gr86_2025/bx_gr86_powertrain.jbeam","w",encoding="utf-8").write(out)
print(len(out))
