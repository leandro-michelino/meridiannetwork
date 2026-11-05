# Project Review - 2026-11-05

## Target

- Repository: https://github.com/leandro-michelino/meridiannetwork
- Region: UK South (London), `uk-london-1`.
- Existing compartment: `Africa_Team/Leandro.Michelino`, OCID ending `36vorq`.
- OCI API queries confirmed the compartment and its parent name.
- Local Terraform input is ignored by Git; credentials and state are excluded.

## Corrections

- CSV exports neutralize spreadsheet formula prefixes, including leading whitespace.
- Inventory CSV honors the selected VCN for VCN rows as well as child resources.
- Environment scope lists accept both comma-separated values and JSON arrays.
- Ansible disables Flow Log creation by default and uses London as its default region.
- Changes to the runtime environment file trigger an API restart.
- Terraform rejects empty, invalid, or globally open IPv4 administrator CIDRs.
- README embeds the rendered OCI architecture and links the editable draw.io source.
- Architecture CIDRs match Terraform defaults; the authoring script checks layout.

## Validation

- Backend regression suite: 73 passed, including configuration parsing, Terraform-to-Ansible
  scope propagation and CSV security/scope checks.
- Browser E2E suite: 8 passed, including desktop/mobile topology, scope selection,
  telemetry controls, connectivity errors, and frontend build metadata.
- Terraform init and validate succeeded with the pinned OCI provider 8.15.0.
- Live Terraform plan: **7 to add, 0 to change, 0 to destroy**.
- Python core lint (`ruff --isolated --select E4,E7,E9,F`) passes.
- Ansible bootstrap syntax check passes.
- Diagram layout checker passes; PNG was exported with draw.io and visually inspected.

## Configuration Synchronization

Backend defaults, frontend fallback and demo home region now use `uk-london-1`.
The region catalog corrects the invalid `eu-london-1` entry. Other region entries
and deliberate multi-region test scenarios remain available.

The inventory renderer passes Terraform region, tenancy and workload compartment
as host variables. Ansible defaults now live in `ansible/playbooks/group_vars/meridian.yml`,
which loads automatically for the inventory group without overriding host scope.
The local `.env.example` uses placeholders; credentials, real environment files,
Terraform input/state and generated inventories remain excluded from Git.

## Before Deployment

This checkout has no prior Terraform state. The plan proposes a new baseline, not an
update to an existing managed deployment. Import existing resources or restore the
correct state before applying if this workload already exists.

The local plan uses documentation CIDR `203.0.113.10/32`. Replace it with the real
office/VPN CIDR before apply. IAM creation, NAT and archive are disabled in this plan.
Configure an existing instance-principal dynamic group and required policies, or
explicitly enable Terraform IAM creation with appropriate privileges.

No apply or deployment was performed. A successful plan validates provider queries
and the proposed configuration; it does not prove runtime connectivity, capacity,
IAM access from a future VM, or application health. HTTPS needs a certificate or
load balancer; the current Nginx baseline listens on HTTP port 80.

The broad inherited Ruff configuration reports existing style/modernization
findings; the core correctness rules above pass. Backend tests emit upstream
Starlette deprecation warnings. These are not evidence of production validation.
