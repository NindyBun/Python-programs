import shutil
import os
import sys

#File path to GTNH inside the instances directory of PrismLauncher
root = os.path.dirname(__file__) +  "/GT_New_Horizons_"
#File path to previous version
source_dir = "2.9.0_Java_17-26/.minecraft"
#File path to new version
destination_dir = "2.9.2_Java_17-26/.minecraft"

#Necessary files to migrate
files_to_copy = [
    "/backups",
    "/config/vendingmachine/favourites",
    "/config/shaders.properties",
    "/ESM",
    "/journeymap",
    "/resourcepacks",
    "/saves",
    "/schematics",
    "/screenshots",
    "/shaderpacks",
    "/TCNodeTracker",
    "/visualprospecting",
    "/BotaniaVars.dat",
    "/localconfig.cfg",
    "/options.txt",
    "/optionsnf.txt",
    "/servers.dat",
]

#Optional files to modify
files_to_modify = [
    ["/config/GregTech/Pollution.cfg", '"Activate Pollution"=true', '"Activate Pollution"=false'],
    ["/config/gtnhintergalactic.cfg", "isCableRenderingEnabled=true", "isCableRenderingEnabled=false"],
    ["/config/lwjgl3ify.cfg", "borderless=false", "borderless=true"],
    ["/config/tectech.cfg", "TESLA_VISUAL_EFFECT=true", "TESLA_VISUAL_EFFECT=false"],
]

if not os.path.exists(root+source_dir):
    print(f"Source Path [", root+source_dir, "] doesn't exist!")
    sys.exit(0)
if not os.path.exists(root+source_dir):
    print(f"Destination Path [", root+destination_dir, "] doesn't exist!")
    sys.exit(0)

print(f"Starting migration from [%s] to [%s]..." % (root+source_dir, root+destination_dir))
for files in (files_to_copy):
    try:
        p = root+source_dir+files
        pp = root+destination_dir+files
        if os.path.isfile(p):
            shutil.copy2(p, pp)
            print("Copied file >> ", files)
        else:
            shutil.copytree(p, pp, dirs_exist_ok=True)
            print("Copied directory >> ", files)
    except FileNotFoundError:
        print("Could not find file >> ", files)
    except PermissionError:
            print("No permissions for file >> ", files)

for files in (files_to_modify):
    try:
        p = root+destination_dir+files[0]
        with open(p, 'r') as file:
            data = file.read()
            data = data.replace(files[1], files[2])
        with open(p, 'w') as file:
            file.write(data)
            print("Modified file >> ", files[0])
    except FileNotFoundError:
        print("Could not find file >>", files[0])
    except PermissionError:
        print("No permissions for file >>", files[0])

print("Done.")