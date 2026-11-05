"""Build the source-backed diagram with Oracle's installed draw.io toolkit."""
import os
from pathlib import Path
import sys

skill = Path(os.environ.get("OCI_DIAGRAM_SKILL", Path.home() / ".codex/skills/oci-architecture-diagrams"))
sys.path.insert(0, str(skill / "scripts"))
from ocidraw import Diagram

root = Path(__file__).resolve().parents[1]
d = Diagram(title="Meridian Network - London")
d.text("Meridian Network | uk-london-1", 20, 0, 1300, 32, size=20, bold=True)
region = d.group("region", "OCI Region - UK South (London)", 260, 60, 1100, 720)
comp = d.group("compartment", "Africa_Team / Leandro.Michelino", 20, 45, 1060, 650, parent=region)
vcn = d.group("vcn", "meridian-dev-vcn\n10.42.0.0/16", 30, 65, 640, 420, parent=comp)
igw = d.icon("igw", 65, 185, parent=vcn, label="IGW", label_pos="top")
subnet = d.group("subnet", "Public subnet\n10.42.10.0/24", 150, 70, 450, 300, parent=vcn)
vm = d.icon("compute", 220, 130, parent=subnet, label="Oracle Linux 9\nNginx :80 -> FastAPI :8080")
user = d.box("Administrator / Browser\nadmin_cidr_blocks only\nTCP 22, 80, 443", 20, 325, 195, 90)
api = d.box("OCI APIs\nIdentity / Core / Search\nPath Analyzer / Logging", 730, 180, 300, 100, parent=comp)
d.connect(user, igw, label="Public access", kind="dashed")
d.connect(igw, vm, label="Scoped ingress")
d.connect(vm, api, label="HTTPS / instance principal")
rt = d.box("Route table\n0.0.0.0/0 -> IGW", 55, 515, 240, 65, parent=comp)
sl = d.box("Security list\nIngress: admin TCP ports\nDefault egress: all", 380, 515, 240, 65, parent=comp)
d.connect(rt, subnet, kind="plain", waypoints=[(455,590),(520,590)])
d.connect(sl, subnet, kind="plain", waypoints=[(780,590),(860,590)])
d.text("Optional (disabled in London plan)", 1010, 470, 300, 28, bold=True)
d.box("NAT Gateway: default egress\nAdmin return routes via IGW", 730, 410, 300, 60, kind="optional", parent=comp)
d.box("Object Storage: action archive\nIAM dynamic group + policies", 730, 505, 300, 60, kind="optional", parent=comp)
d.text("Solid: traffic intent | Dashed: user access | Plain: subnet associations", 20, 805, 1320, 24)
warnings = d.check()
if warnings:
    raise SystemExit("\n".join(warnings))
out = root / "docs/assets/meridian-architecture"
d.save(str(out.with_suffix(".drawio")))
if not d.render(str(out.with_suffix(".png"))):
    raise SystemExit("draw.io PNG export failed")
