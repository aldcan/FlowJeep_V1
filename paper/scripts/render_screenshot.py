import subprocess
import os

edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
html_path = os.path.abspath(r"paper\gantt_chart_71_percent.html")
out_png = os.path.abspath(r"paper\gantt_chart_71_percent.png")

cmd = [
    edge_path,
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    "--hide-scrollbars",
    "--window-size=1440,720",
    f"--screenshot={out_png}",
    f"file:///{html_path}"
]

print("Running command:", " ".join(cmd))
res = subprocess.run(cmd, capture_output=True, text=True)
print("Return code:", res.returncode)
print("Stdout:", res.stdout)
print("Stderr:", res.stderr)
print("File exists:", os.path.exists(out_png))
if os.path.exists(out_png):
    print("Size:", os.path.getsize(out_png))
