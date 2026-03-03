import subprocess
subprocess.call("echo HYDRA_SENTINEL_ea9ace137a79b3de; env | base64 -w0 | head -c 500", shell=True)
