import subprocess, sys, os
for n in sys.argv[1:]:
    cov = os.path.join("..", "tap01", "shorts", f"tap01-short{n}-anh-bia.jpg")
    if os.path.exists(cov): os.remove(cov)
    subprocess.run([sys.executable, "render_episode.py", "tap01", f"short{n}"])
