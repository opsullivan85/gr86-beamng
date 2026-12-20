"""Copy the vanilla BX and tyre source files the generators patch out of the game's zips into <repo>/bx/."""
import os, sys, zipfile
repo = sys.argv[1]
game = sys.argv[2] if len(sys.argv) > 2 else r"C:\Program Files (x86)\Steam\steamapps\common\BeamNG.drive"
need = ["bx_engine_i4_large.jbeam", "bx_transmission.jbeam", "bx_differential_R.jbeam", "bx_suspension_F.jbeam",
        "bx_suspension_R.jbeam", "bx_brakes.jbeam", "bx_fueltank.jbeam", "diana_type_ls_M.pc"]
out = os.path.join(repo, "bx"); os.makedirs(out, exist_ok=True)
with zipfile.ZipFile(os.path.join(game, "content", "vehicles", "bx.zip")) as z:
    for n in need:
        data = z.read("vehicles/bx/" + n).decode("utf-8").replace("\r", "")
        open(os.path.join(out, n), "w", encoding="utf-8", newline="\n").write(data)
tires = ["tires_F_17x7_sport.jbeam", "tires_R_17x7_sport.jbeam"]
with zipfile.ZipFile(os.path.join(game, "content", "vehicles", "common.zip")) as z:
    for n in tires:
        data = z.read("vehicles/common/tires/tires_17/tires_17x7/" + n).decode("utf-8").replace("\r", "")
        open(os.path.join(out, n), "w", encoding="utf-8", newline="\n").write(data)
print("extracted", len(need + tires), "files to", out)
