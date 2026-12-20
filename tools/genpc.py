import json, sys
S = sys.argv[1]
pc = json.load(open(S + "/bx/diana_type_ls_M.pc"))
p = pc["parts"]
# remove RHD-specific keys, add LHD equivalents
for k in ["bx_gauges_rhd", "bx_shifter_rhd"]:
    p.pop(k, None)
p.update({
    "bx_dashboard": "bx_dashboard_lhd",
    "bx_gauges_lhd": "bx_gauges_lhd",
    "bx_shifter_lhd": "bx_shifter_M_lhd",
    "bx_mirror_L": "bx_mirror_L",
    "bx_mirror_R": "bx_mirror_R",
    "bx_headlight_L_fixed": "bx_headlight_L_fixed",
    "bx_headlight_R_fixed": "bx_headlight_R_fixed",
    # powertrain
    "bx_engine": "bx_engine_gr86_fa24",
    "bx_engine_ecu_i4_large": "bx_engine_ecu_gr86",
    "bx_engine_internals_i4_large": "bx_engine_internals_i4_large",
    "bx_intake_i4_large": "bx_intake_i4_large",
    "bx_exhaust_i4": "bx_exhaust_i4",
    "bx_transmission": "bx_transmission_gr86_6M",
    "bx_flywheel": "bx_flywheel",
    "bx_differential_R": "bx_differential_R_gr86_torsen",
    "bx_finaldrive_R": "bx_finaldrive_R_gr86_410",
    # chassis
    "bx_brake_F": "bx_brake_F_gr86",
    "bx_brake_R": "bx_brake_R_gr86",
    "bx_strut_F": "bx_strut_F_gr86",
    "bx_coilover_R": "bx_coilover_R_gr86",
    "bx_swaybar_F": "bx_swaybar_F_gr86",
    "bx_swaybar_R": "bx_swaybar_R_gr86",
    "bx_steering": "bx_steering_gr86",
    "bx_power_steering": "bx_power_steering_gr86",
    "bx_gr86_DSE": "bx_gr86_DSE",
    "bx_fueltank": "bx_fueltank_gr86",
    "bx_strut_bar": "",
    # wheels & tires: 17x7 5-lug, 215/45R17 summer
    "bx_hub_F": "bx_hub_F_5",
    "bx_hub_R": "bx_hub_R_5",
    "wheel_F_5": "ibishu_wheel_09a_17x7_F",
    "wheel_R_5": "ibishu_wheel_09a_17x7_R",
    "tire_F_17x7": "tire_F_215_45_17_sport",
    "tire_R_17x7": "tire_R_215_45_17_sport",
    # trim / cosmetics
    "paint_design": "",
    "skin_interior": "bx_skin_interior_black",
    "bx_steer": "bx_steer_airbag",
    "bx_lettering_grille_fixed": "bx_badge_F_grille_fixed_ibishu",
    "bx_lettering_trunk_coupe": "",
    "bx_spoiler_coupe": "",
    "bx_ABS": "bx_ABS",
})
for k in ["bx_engine_ecu_i4", "bx_engine_internals_i4", "bx_intake_i4", "wheel_F_4", "wheel_R_4", "tire_F_15x7", "tire_R_15x7"]:
    p.pop(k, None)
pc["parts"] = dict(sorted(p.items()))
pc["vars"] = {"$headlightPitchComp": 0.4}
white = {"baseColor": [0.92, 0.92, 0.91, 1.2], "metallic": 0.0, "roughness": 0.55, "clearcoat": 1.0, "clearcoatRoughness": 0.04}
pc["paints"] = [white, white, white]
pc["licenseName"] = "GR86"
open(S + "/mod/vehicles/bx/gr86_2025_base_M.pc", "w").write(json.dumps(pc, indent=2))
info = {
    "Configuration": "GR86 2025 Base (6M)",
    "Description": "2025 Toyota GR86 base-trim replica built on the Ibishu BX coupe: 2.4L 228 hp / 184 lb-ft, 6-speed manual, 4.10 Torsen LSD, 215/45R17 summer tires, white.",
    "Drivetrain": "RWD", "Transmission": "Manual", "Fuel Type": "Gasoline", "Induction Type": "NA",
    "Body Style": "Coupe", "Country": "Japan", "Years": {"min": 2025, "max": 2025},
    "Config Type": "Custom", "Value": 30500, "Weight": 1275, "Power": 228, "Torque": 250,
}
open(S + "/mod/vehicles/bx/info_gr86_2025_base_M.json", "w").write(json.dumps(info, indent=2))

# --- winter variant: same car, studded winter tires on the stock wheels ---
pc["parts"]["tire_F_17x7"] = "tire_F_215_45_17_gr86_studded"
pc["parts"]["tire_R_17x7"] = "tire_R_215_45_17_gr86_studded"
open(S + "/mod/vehicles/bx/gr86_2025_winter_M.pc", "w").write(json.dumps(pc, indent=2))
info["Configuration"] = "GR86 2025 Winter (6M)"
info["Description"] = "The stock 2025 GR86 base on 215/45R17 studded winter tires: much more grip on ice and snow, less on bare tarmac."
info["Value"] = 31300
open(S + "/mod/vehicles/bx/info_gr86_2025_winter_M.json", "w").write(json.dumps(info, indent=2))
