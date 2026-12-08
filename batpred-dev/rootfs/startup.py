import os
import sys
import urllib.request
import shutil
import time
print("Bootstrap Predbat")

root = "/config"
batpred_repository = "Scholdan/batpred"
batpred_revision = "ece34c1f932c89688c100a83f93586720cae806a"
batpred_build = "ha/additional-loads-joint-heat-preview"


def copy_tree_contents(source, target, skip_files=None, skip_dirs=None):
    skip_files = skip_files or []
    skip_dirs = skip_dirs or []
    for name in os.listdir(source):
        if name in skip_files or name in skip_dirs:
            continue
        source_path = os.path.join(source, name)
        target_path = os.path.join(target, name)
        if os.path.isdir(source_path):
            shutil.copytree(source_path, target_path, dirs_exist_ok=True)
        else:
            shutil.copy2(source_path, target_path)

# Check if config exists, if not run locally
if not os.path.exists(root):
    root = "./"

# Use one tested revision on every startup, rather than following a moving branch.
preserved_config = [name for name in ["apps.yaml", "secrets.yaml"] if os.path.exists(os.path.join(root, name))]
download_url = "https://github.com/{}/archive/{}.zip".format(batpred_repository, batpred_revision)
save_path = os.path.join(root, "batpred.zip")
print("Downloading Predbat {}".format(download_url))

try:
    urllib.request.urlretrieve(download_url, save_path)
    print("Predbat downloaded successfully")
except Exception as e:
    print("Error: Unable to download Predbat - {}".format(str(e)))
    sys.exit(1)

print("Unzipping Predbat")
unzip_root = root + "/unzip"
if os.path.exists(unzip_root):
    shutil.rmtree(unzip_root)
os.makedirs(unzip_root)
shutil.unpack_archive(save_path, unzip_root)
# GitHub normalises branch names in the archive directory; discover it instead
# of assuming that it matches the ref (especially for slash-containing refs).
source_paths = [os.path.join(unzip_root, name, "apps", "predbat") for name in os.listdir(unzip_root)]
source_paths = [path for path in source_paths if os.path.isdir(path)]
if len(source_paths) != 1:
    print("Error: Downloaded archive must contain one apps/predbat source directory")
    sys.exit(1)
predbat_path = source_paths[0]
copy_tree_contents(predbat_path, root, skip_files=preserved_config, skip_dirs=["config"])
copy_tree_contents(os.path.join(predbat_path, "config"), root, skip_files=preserved_config)
with open(os.path.join(root, "git_version.txt"), "w") as version_file:
    version_file.write("{} {}\n".format(batpred_build, batpred_revision[:12]))
shutil.rmtree(unzip_root)


print("Startup")
os.system("cd " + root + "; python3 hass.py")

print("Shutdown, sleeping 20 seconds before restarting")
time.sleep(20)
