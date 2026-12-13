# Active Directory login and administration with AAP

Patch **0.5.1** adds linked supporting-code rationale at the two native filter
callers and corrects the plugin-relative link. Patch implementation `49c7a04ded03468dc41e8d2b114ae1ff61fab157`
is fresh remote-verified. Functional 0.5.0 behavior and its existing test evidence
are unchanged; no live deployment is inferred.

Source version **0.5.1** (authoritative [`VERSION`](VERSION)) adds deployment-only
removal receipts and exact shared VM consumer evidence. This is the coordinated
source delivery from 0.4.3. Implementation `4950537fb90fb57a9a9c011a7cdd8e54a5103785` was independently
verified on remote main; live deployment and cleanup remain unverified.

The coordinated **Remove UseCase from AAP** workflow plans first, cleans up
tracked infrastructure, removes AAP content, reverses AAP configuration, then
verifies the result. This repository supplies its infrastructure evidence and
owning reversal behavior; the private CaC and CoP path manage AAP objects/settings.
Only the last shared VM consumer may retire a proven deployment-created guest.
That guest is a volatile complete unit, including its later workload data and
snapshots. Pre-existing/reused VMs, separate workload-created resources and shared
backend/base images remain preserved. Unknown provenance or later conflicting
changes block cleanup rather than being guessed away.

## Shared VM consumers across AAP instances

Source verification: **all 14 focused receipt tests passed in 2.046s** on
ansible-core **2.20.10** / Python **3.12.15**. Coverage includes actual provider
identity, references, nil/provider mismatch refusal, prior-creation repeats and
unknown-controller guards.
Unknown pre-existing controller bootstrap remains blocked. A consumer reference
does not supply previous passwords, forest or membership state.
These are isolated source fixtures, not a live provider/guest read or a deployed
removal test. Commits and fresh remote publication remain part of the
coordinated delivery. General shared-object versioning stays deferred.

The user approved one shared, whole-file Vault-encrypted VM consumer registry in
private AutoDeploy CaC, alongside its per-AAP records. Consumers are exact
AAP-instance/project pairs. A deployment-created VM is retired only after its
last consumer releases it; its original creation evidence remains provenance,
not per-project ownership. Reused/pre-existing VMs do not become deployment-created
when another use case references them.

This owning deployment emits the actual libvirt provider UUID from the
capabilities host UUID and the exact domain UUID for every selected created or
reused guest. Provider aliases, IP addresses, names and credential fields are not
provider identity. References do not authorize unknown guest bootstrap or replace
creation/file/NIC/NVRAM evidence. Existing mutation guards, protected inputs and
shared backend/base-image preservation remain in force.

The existing native libvirt collection does not expose host capabilities UUID;
a bounded read-only `virsh capabilities` supplies that missing observation. No
new helper, dependency, service, CMDB or credential source is selected. The
approved decision was recorded before producer changes. Publication and live
acceptance remain separate outcomes.

Ansible Automation Platform (AAP) users sign in with their
Active Directory (AD) account over LDAPS. AD group membership decides which
AAP teams they join, and the teams hold scoped permissions on regional
automation resources. AAP also administers the AD side: the domain
controller, its OUs, groups and users are declared in configuration and
applied with the native `microsoft.ad` modules.

This repository holds only execution code and documentation. Every
environment value (domain, names, addresses, users) and every secret lives in
the private repository `AAP-ActiveDirectory-secrets`.

## Deployment-only infrastructure receipts — first draft

The approved Remove UseCase from AAP scope covers only effects created by
Deploy UseCase. This project records exact deployment-created domain
controller identities in protected per-AAP-instance receipts held by the
existing private AutoDeploy CaC repository. Generic bounded retirement removes
only proven last-consumer guests and their recorded disk/NVRAM/DHCP resources.
Separate workload-created resources and unrelated/pre-existing guests stay outside
selection; later data inside a deployment-created DC retires with that VM.

A tracked deployment must refuse to change an unknown pre-existing domain
controller. AD passwords, forest promotion, users, group membership and installed
certificates cannot be reversed safely without their original protected state.
Only a complete previous receipt proving the exact deployment-created UUID and
unchanged disk/NIC identities permits continued configuration of that guest.
Ordinary deployments without receipt output keep their existing behavior.

Tracked new UEFI creation binds its VARS file to
`<existing_vm_dir>/<name>.nvram` through the existing shared `windows_vm` role's
optional native `boot_opts.nvram` argument. Before deployment the disk, NVRAM
file and matching current/persistent DHCP reservation must be absent. Readback
must prove the actual UUID, disk, NIC/MAC/IP and NVRAM path, with regular files
and unchanged shared network structure. BIOS guests omit NVRAM ownership.
This supersedes the initial pre-effect UEFI refusal recorded in the history;
it adds no directory, service or credential source.

AutoDeploy passes `usecase_infra_receipt_file` and optionally
`usecase_infra_previous_receipt_file`. An incomplete receipt is written before
effects, actual created identities are retained before guest configuration, and
completeness is set only after every selected stage and the existing verified
LDAPS handshake succeeds. Earliest baseline and prior exact creation identity
survive repeats. Partial failures require explicit reconciliation.

`external_effects` and `hooks` are empty deliberately: no separate network,
hypervisor service, AAP guest interface or host configuration is changed. All
persistent effects are within the recorded created DC and its exact disk/NVRAM/
DHCP identities; the generic retirement path handles those. No previous password,
certificate or AD membership value is guessed or restored on an unknown guest.

`playbooks/filter_plugins/ad_infra_receipts.py` is a pure-data provenance
validator. CoP manages AAP objects and does not model file-creation ownership or
DC rollback. The helper uses standard XML parsing and Ansible's error type,
with no API, filesystem or subprocess effects. Existing native libvirt modules,
one bounded persistent-XML `virsh` read and the existing certified Windows/AD
modules perform the actual work. The native module has no persistent-XML flag,
which is the reason for that specific read fallback.

Run source regressions in the existing Ansible Python environment:
`python3 -m unittest discover -s tests -p test_ad_infra_receipts.py -v`.
The focused suite exercises fresh BIOS/UEFI receipts, exact repeats, unknown
preexisting DC refusal, orphan/collision guards, changed identities, partial
failure and native capture/prior-load expressions. These source checks do not
establish live creation, LDAPS configuration or retirement. A full authorized
deployment/removal functional run remains required; no target action is implied.

## AAP use-case label (0.4.3)

The canonical AAP label is `windows_ad` on every active owned job template,
workflow template where present, and inventory. The regional RBAC demo
resources use the same label in their owning organization. Inventory `labels`
are relationship metadata: the pinned certified inventory module does not expose
that association, so AutoDeploy applies it through its maintained post-dispatch
relationship step. The ordinary CoP roles continue to manage label definitions
and template associations. No new template, schedule or workload is introduced.

For the earlier 0.4.3 label patch, verification covered source parsing, exact
label sets and preservation of other object fields. Live label readback and repeat-apply
acceptance are recorded separately by the deployment owner; this source entry
does not claim that either has run.


The authorized label-only rollout is limited to the selected base-configured
test AAP. Production/main AAP is excluded. This does not deploy missing use cases or launch their workloads.

## Continuation and evidence boundaries

The earlier continuation checkpoint recorded **0.3.0** in this repository and
its private companion. Source subsequently advanced through **0.4.3**; this
coordinated lifecycle source is **0.5.0**. Those historical acceptance records
do not establish a fresh 0.5.0 deployment or removal. Read this README, the
[decision history](design_decisions_history.md), [demo guide](docs/demo-guide.md)
and [remaining work](TODO.md) together. The private companion owns the matrix,
AAP object trees and encrypted inputs; AutoDeploy owns the shared VM role,
shared CA/key source and definition deployment. Do not copy
those shared protected values or restore archived Windows-owned AD code.

The shared-role infrastructure path was exercised in the December 8–9
rebuild with AD **0.2.0**. Its old two-user smoke passed only after background
reconciliation; that result did not establish immediate first-login access.
The [published cross-project record](https://github.com/kvegh/aap-autodeploy-configascode/blob/0a80236f32cedaf7bcfec0ab607fc4844a411457/design_decisions_history.md)
preserves that earlier failure and recovery. Later **0.3.0** content-stage
verification covers all twelve configured users, a separately owned cold user,
an unchanged repeat and cleanup, as detailed below and in this repository's
history. It starts with working infrastructure/configuration and does not
establish a fresh 0.3.0 infrastructure rebuild or a vendor first-login fix.

The old explanation of a possible AD mapping delay is superseded by the
December 9 native authorization/rollback/cache evidence. The gateway's rejected
permission push and the cached success state are distinct problems. An
uninstalled cache-after-commit proposal was diagnostic work only; it was not
selected as a vendor patch and does not fix the rejected gateway push.
No fixed AAP version has been verified. Preserve the existing version guard,
later-user limitation and cold-first-login removal test.

Self-service password reset/unlock through Automation Portal remains deferred;
the ordinary AAP UI was not accepted as that portal. Domain join, Kerberos,
compliance and a broader repeat-run/formal review campaign also remain future
work. [TODO.md](TODO.md) retains the portal's constraints and the two separate
review campaigns' resume and acceptance conditions, with source record IDs and
2026-12-13 necessity estimates. The old Beads database is not required to
understand that deferred work. Generic shutdown/retire belongs to AutoDeploy
and has separate acceptance;
its existence does not authorize VM retirement or replace this project's
verification. Historical test permissions do not authorize a new live run.

This documentation review changes no deployment. Repository-only continuation
still needs the established protected access and current selected target;
fresh-agent recreation has not been demonstrated by this review.

## Runtime inventory from Git (0.4.0)

The private companion now supplies its runtime domain/connection values, host
and WinRM group as standard `inventory/hosts.yml`. One manual content apply
registers a native SCM source and private inventory-only project using the
existing repository credential. Later runtime values refresh before jobs with
cache timeout zero. Public playbooks remain in the existing public AAP project.
Ordinary AAP objects, including the regional RBAC mock inventories, remain
manual-apply. Infrastructure configuration and secrets keep their existing
private owners.

Use an existing Ansible installation for the source check:

```sh
ansible-inventory -i <private-checkout>/inventory/hosts.yml --list --export
```

Parser/semantic checks are local source validation. The new source must still be
applied and verified on an authorized AAP, followed by the existing
**Active Directory - Smoke Test** with its protected inputs. No new live migration,
fresh infrastructure rebuild or vendor fix is established by this change.

## Demo story

> "We maintain people and their regional group memberships in Active
> Directory. When someone signs in, AAP checks AD and puts them into the
> matching AAP teams. Those teams already have permissions on the country's
> local resources or on its EU-approved resources, at the person's reader,
> executor or admin level."

Two blocks:

1. **AD login to AAP**: LDAPS authenticator, nested AD groups mapped to AAP
   teams, teams with object-scoped roles over a country matrix.
2. **AD user administration from AAP**: the job template
   **Active Directory - Add User** creates an AD user in a country and role
   group; see the first-login limitation below.

The presenter walkthrough is in [docs/demo-guide.md](docs/demo-guide.md).

## Country matrix

- 4 user cohorts: DK, NO, NZ, HU; each with a reader, executor and admin
  user (12 users).
- 24 groups: 12 global groups (`GG`, people: one per country and role) and
  12 domain-local groups (`DL`, access: one per access scope and role).
- 4 access scopes: DK, NO, EU, NZ. EU-approved access = DK + NO + HU (the
  DK, NO and HU global groups are members of the EU domain-local groups).
- 5 resource sets owned by countries: `DK-local`, `NO-local`,
  `DK-EU-approved`, `NO-EU-approved`, `NZ-local`. Each has one inventory, one
  mock host, one synthetic credential, one project and two inert mock job
  templates (`Read`, `Simulate Change`).
- 12 AAP teams (4 scopes x 3 roles), each mapped from one DL group.

| Cohort | DK-local | NO-local | DK-EU-approved | NO-EU-approved | NZ-local |
| --- | --- | --- | --- | --- | --- |
| DK | yes | - | yes | yes | - |
| NO | - | yes | yes | yes | - |
| HU | - | - | yes | yes | - |
| NZ | - | - | - | - | yes |

The role selects the permission level within the allowed sets: reader =
view; executor = view the project, use inventory and credential, execute the
job templates; admin = administer the scoped resources. Hungary owns no
resource set; EU is a clearance, not an owner.

The matrix is `aap-config/ad-matrix.yml` of the private repository; the
infra playbook reads it directly. The AAP trees there (teams, maps, resource
sets, role assignments, smoke test expectations) repeat its values, because
the CoP filetree format cannot refer to another file: change both together.

## Structure

```
playbooks/
  aap-infra.yml           domain controller VM, forest, AD objects, LDAPS
                          (AutoDeploy deployer, infra node)
  mock-regional-job.yml   inert job of the 10 regional job templates
  prepare-demo-access.yml explicit affected-version preparation and full check
  smoke-test.yml          all-user AD access regression (observational job)
  tasks/smoke-user.yml    per-user team/resource/capability checks
  ad-user-add.yml         new AD user in a country/role group (job template)
collections/
  requirements.yml        ansible.windows, microsoft.ad, community.crypto
docs/
  demo-guide.md           presenter walkthrough
```

The private repository provides `aap-infra/ad-infra.yml` (VM, network,
connection, CA source paths), `aap-config/` (matrix, organization, teams,
LDAPS authenticator and maps, view-only role definitions), `aap-content/`
(hub collections, resource sets, role assignments, admin project,
credentials, inventory, smoke test and Add User job templates) and the
vaulted `env_variables.yml`.

## Topology

```
  Internet
     |
  management network (libvirt NAT, "internal")
     |-- AutoDeploy main AAP VM (DHCP): the deployer and the target AAP
     |-- win-ad   Windows Server 2025, AD DS + DNS, LDAPS on 636
                  (libvirt DHCP host entry, fixed address in .30-.39)
```

win-ad and the main AAP share the management network of one KVM hypervisor.
On it this use case uses the addresses .30-.39 (AutoDeploy address plan,
user decision 2026-12-08; .20-.29 is Windows patching).
AAP connects to win-ad by address (LDAPS and WinRM); no DNS entry is needed.

## Deploy flow

The AD use case is deployed onto the main AAP (the first AAP AutoDeploy sets
up; AD logins work beside the local users, tested on v39 on 2026-12-12; no
separate AD AAP any more) with the AutoDeploy use case deployer, catalog entry
**Active Directory** (`infra_repository: kvegh/AAP-ActiveDirectory`,
`infra_ref: main`, `infra_playbook: playbooks/aap-infra.yml`). Its workflow
runs three nodes:

1. **Infra** (`playbooks/aap-infra.yml`, see below): win-ad with the forest,
   the AD objects and the LDAPS certificate.
2. **Config** (`aap-config/` of the private repository): the regional
   organization with the hub Galaxy credentials, 12 teams, the LDAPS
   authenticator, its login/organization/team maps, the view-only role
   definitions.
3. **Content** (`aap-content/`): hub collections, the five resource sets
   (credential, inventory, mock host, project, two job templates each), the
   team role assignments, the admin project, credentials and inventory, the
   job templates **Active Directory - Smoke Test** and
   **Active Directory - Add User**.

The content node installs definitions only, including **Active Directory -
Prepare demo access**. It runs neither that operation nor **Active Directory -
Smoke Test**. Launch preparation or the observational test separately; see
[explicit preparation](#explicit-demo-access-preparation).

### Infra: `playbooks/aap-infra.yml`

The deployer clones this repository and the private repository and runs,
from this checkout:

```
ansible-playbook --inventory localhost, --vault-id cac@<password file> \
  -e usecase_target_aap=<AAP VM name> \
  -e usecase_secrets_dir=<absolute path of the -secrets checkout> \
  -e autodeploy_secrets_dir=<absolute path of the AutoDeploy private checkout> \
  playbooks/aap-infra.yml
```

Steps: the VM on the hypervisor with AutoDeploy's shared role `windows_vm`
(`aap-autodeploy-configascode`, `playbooks/roles/windows_vm/`; user decision
2026-12-08, shared with Windows patching): for a win-ad that is not defined
yet a DHCP host entry from the private configuration, a full sparse copy of
the base image to `<vm_dir>/win-ad.qcow2`, virt-install (q35, SATA, e1000e,
VNC on 127.0.0.1, UEFI, not autostarted) and a wait for the WinRM login. An
existing win-ad is not checked or changed (the former NIC check is dropped,
user decision 2026-12-08). The deployer puts AutoDeploy's `playbooks/roles`
on `ANSIBLE_ROLES_PATH`; a run by hand needs the same. Then WinRM as Administrator with the
base image's password, which is also the domain Administrator's password
(the forest keeps it; user decision 2026-11-26, no separate domain
Administrator secret, no password change); evaluation rearm (new VM only); OS version check; host name; evaluation
activation; LDAPS certificate; the forest (`microsoft.ad.domain`, reboots);
OUs, groups, the LDAP bind account and the 12 users
(`microsoft.ad.ou/group/user`, loops over the matrix); finally a TLS check
of LDAPS against the AutoDeploy CA. Rerunnable: an existing VM (with its
host entry) is left as it is, AD objects are declared state, and a valid LDAPS
certificate is kept.

**Evaluation rearm.** A win-ad created in this run gets
`slmgr.vbs /rearm` and a reboot right after the first login, before
activation and the forest, so every clone starts a full evaluation period
instead of the base image's clock (user decision 2026-11-24, as in Windows
patching). An existing VM is never rearmed: the Server 2025 image allows one
rearm only.

**Contract with the deployer** (AutoDeploy v0.5.0 or later):

| Variable | Content |
| --- | --- |
| `usecase_target_aap` | target AAP instance identity, binding tracked receipts |
| `usecase_secrets_dir` | checkout of `AAP-ActiveDirectory-secrets` |
| `autodeploy_secrets_dir` | checkout of the AutoDeploy private repository |
| vault ID `cac` | opens both vaults (same password) |

The AutoDeploy private repository is the shared storage for values several
use cases need (user decision 2026-11-24, don't copy). The playbook reads
from it and keeps no copy: from the vault
`usecases/autodeploy/env_variables.yml` the SSH key of the automation
account (`vaulted_controller_credentials_hypervisor_ssh_key_data`),
the Windows Server base image's local Administrator password
(`vaulted_windows_base_image_admin_password`) and the CA key
`vaulted_autodeploy_ca_key`; the certificate
`all.vars.autodeploy_ca_cert` from AutoDeploy's standard YAML inventory
`usecases/autodeploy/inventory/hosts.yml` (the private path is configured in
`aap-infra/ad-infra.yml`). The inventory is loaded with `include_vars`; only the
certificate is selected, leaving unrelated runtime expressions unevaluated.
Version 0.4.0 requires the matching private AD 0.4.0 and AutoDeploy inventory
migration; historical CoP inventory metadata is no longer the CA data source.

The LDAPS certificate is issued on localhost with `community.crypto`
(`x509_certificate`, provider `ownca`): subject and DNS SAN = the DC's FQDN
(AD DS selects its certificate by it), IP SAN = win-ad's address (AAP
connects by address), Server Authentication, 825 days. It travels as a PFX
with a random one-time password and is imported into the computer store with
a non-exportable key; the CA certificate goes into the computer's trusted
roots. AAP trusts the certificate because the AAP installer got the same CA
(`ca_tls_cert`).

Needs from the deployer's execution environment: Python `pywinrm` and
`cryptography` (present in `ee-proj-aap-cac` 2.0.0), an SSH client,
`community.libvirt` for the `windows_vm` role (from the deployer's own
collections, which the nested run sees); the
collections of `collections/requirements.yml` are installed by the deployer
from the default galaxy server when the EE lacks them (it lacks all three).
The deployer must run on an AAP VM of the same hypervisor (it reaches the
hypervisor and win-ad on the management network).

## Documented shortcuts and tradeoffs

This is a functional demo, not a security reference.

1. **No Windows Update on win-ad.** The domain controller gets the
   evaluation activation (an unactivated evaluation shuts down hourly after
   10 days) but runs the base image's patch level. If AD or LDAPS problems
   trace back to missing updates, `ansible.windows.win_updates` is added back
   (user decision 2026-11-23).
2. **One instance per hypervisor.** VM name, MAC and address of win-ad are
   fixed in the configuration; several AAPs may run on the hypervisor, but
   only one of them deploys this use case. A second AD use case needs its own
   values.
3. **One shared demo password** for the 12 users (one secret for the
   presenter); also used by users created with **Add User**.
4. **Dynamic address on the DC.** win-ad keeps its DHCP-configured NIC; the
   libvirt host entry makes the address fixed in practice.
5. **WinRM with NTLM and an unverified self-signed listener certificate**
   (base image), as in Windows patching.

## Automated functional tests

- `aap-infra.yml` ends with a TLS handshake to win-ad:636 verified against
  the AutoDeploy CA, plus a subject check.
- **Active Directory - Smoke Test** signs in normally as all 12 configured
  demo users through the LDAPS authenticator. It checks each user's exact
  gateway and controller teams, visible regional job templates, inventories,
  projects and credentials, plus 189 launch/edit permission assertions. Readers
  cannot launch jobs; executors can launch within their scope; admins can edit
  their scoped resources. No automation job is launched by this read-only test.
  The existing private matrix supplies expectations; no demo identity or secret
  is embedded in the code. Responses must be complete (no unvisited page).
  HTTP 429 has two bounded five-second retries; other failures produce a failed
  AAP job with a sanitized user/check summary.

The URI calls are necessary here: object-management modules do not verify an
end user's gateway membership and controller `user_capabilities` responses.
This extends the existing native YAML test without a new framework or runtime
dependency. The normal job needs the existing demo-user credential, inventory,
trusted AAP certificate and matching private test expectations.

A successful test of existing users does not establish cold first-login
behavior. Controlled testing uses a separate temporary identity and preserves
all configured demo users. The upstream defect and workaround limits are below.

Local checks without targets: `ansible-playbook --syntax-check` on every
playbook, `yamllint`.

## Conventions

- Playbooks: `playbooks/<object>-<action>.yml` or the deployer's fixed name
  `aap-infra.yml`; one per job template.
- Variables: snake_case; configuration prefixed `ad_infra_` (infra) and `ad_`
  (matrix, job templates); playbook-internal by purpose (`smoke_`, ...).
- The smoke test defaults to `no_log: true`; only explicit sanitized failure
  messages and per-user pass summaries are visible. Other playbooks keep their
  existing secret protection.
- Native modules first; inline PowerShell only for Windows licensing (no
  module), as in Windows patching.

## Relation to Disconnected Windows patching

The AD part was developed inside `kvegh/disconnected-windows-patching` and is
split out into this own use case (2026-11-23). The old code stays in that
repository's `archive/` as reference only; this repository is a fresh
implementation of the decided design. Both use cases use Windows Server VMs
on the same kind of KVM hypervisor, the same base images and the same
evaluation activation, but they are deployed independently.

## Versioning

`VERSION` holds the semantic version; history in
[design_decisions_history.md](design_decisions_history.md), open work in
[TODO.md](TODO.md).

## AAP 2.7 first-login workaround

[AAP-102555](https://redhat.atlassian.net/browse/AAP-102555) describes missing
controller access on the first external-authenticator login. Gateway team
membership exists, but its permission push is rejected with HTTP 403. The native
resource sync later repairs the controller assignments. Our controlled tests also
found a cached success hash surviving the rejected request's database rollback.

The historical AutoDeploy 0.22.0 / AD 0.3.0 content-stage integration performed
this sequence automatically. That invocation is withdrawn in 0.4.0: AutoDeploy
installs definitions only. The operator must explicitly launch **Active Directory -
Prepare demo access** with matching AD source/configuration **0.4.0** to:

1. Authenticate each configured demo user through gateway.
2. On the verified affected combination, AAP **2.7** and controller **4.8.14**,
   run `awx-manage resource_sync user team organization` in the existing
   controller task container as its service owner.
3. Run **Active Directory - Smoke Test** and require success for all 12 users,
   exact gateway/controller teams, regional resources and effective permissions.

Authentication must precede reconciliation: users who have never authenticated
are absent from gateway and cannot be synchronized. Reconciliation checks both
its exit code and its resource/assignment summaries; exit zero alone is
insufficient. It reconciles the selected AAP's gateway resources, not AD itself.
The existing private configuration and credentials supply all inputs.

This is an explicitly launched workaround for the configured users. It does not repair
AAP's first-login implementation or prepare arbitrary users created later with
**Add User**. Those users may lack controller access until the existing periodic
sync runs (approximately 15 minutes). No vendor files, service restarts, new timer,
manual role grants or permission exceptions are required.

The explicit job refuses unknown or unverified component versions before user
login or reconciliation. Run the separate observational Smoke Test on other
versions; this does not claim a newer release fixes the bug. After an AAP upgrade, verify a genuinely
new user's immediate team-based access before removing or extending the version
guard. Remove the workaround only after that regression passes without a sync.
No fixed product version has been verified.

`ansible.platform` and `ansible.controller` manage declared objects and grants;
they do not expose the native resource-registry reconciliation operation. The
installed management command addresses that gap. The smoke test retains URI
requests because management modules do not show an ordinary user's effective
permissions. API requests use the gateway URL with certificate verification, as
required by the [AAP 2.7 CaC guidance](https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7/configure-set_up_automation_environment_for_casc).

Launch **Active Directory - Prepare demo access** explicitly to prepare the
configured users and require the complete existing access test, or launch
**Active Directory - Smoke Test** alone for an observational check. The latter
never repairs access. Installing content runs neither job. Both require matching
published source/private configuration and trusted AAP TLS. Failed identity,
team, resource or capability assertions fail the job.

Historical validation on 9 December 2026 used AAP 2.7/controller 4.8.14 and the existing
Python 3.12.15/core 2.20.10 EE: the normal AD content deployment and full
twelve-user access test passed. A separately owned first-login reader obtained
its exact scoped access after the integrated sync, before periodic fallback.
The decision history records the repeated apply and preservation evidence.
This test scope starts with working AD infrastructure/configuration; it does
not claim a fresh infrastructure rebuild or a corrected vendor login path.

## Explicit demo-access preparation

The new **Active Directory - Prepare demo access** job runs only when explicitly
launched. Its `playbooks/prepare-demo-access.yml` first requires the native API
credential's HTTPS origin to equal the fixed selected AAP, reads the existing
Smoke Test definition and twelve-user matrix through certified controller lookup,
and checks the exact affected AAP 2.7/controller 4.8.14 versions before changes.
It resolves exactly one target reservation, authenticates the twelve configured
users, preserves the complete-user-list/orphan guards, runs the existing native
reconciliation and requires its complete error-free terminal summary. It then
launches and waits for the unchanged observational Smoke Test.

The native Machine credential **Active Directory AAP SSH** reuses the established
shared automation key. Existing **AutoDeploy - AAP API** and **Active Directory
demo user** credentials supply API access and the demo password. Runner owns the
injected key lifecycle. Fixed nonsecret connection metadata is rendered from
AutoDeploy's canonical runtime inventory during manual CaC apply; runtime needs
no AutoDeploy checkout or Vault file. Existing SSH/TLS and selected-target
sudo/service-owner controls remain. No credential source or identity is rotated.

No certified configuration module exposes native `resource_sync`, so the guarded
management command is retained. The certified lookup and job-launch module cover
AAP definition access and the final test. Read-only URI calls retain the actual
component/user response and normal AD authentication checks; admin object
modules would bypass that path. No custom plugin, daemon or implicit job hook is
introduced. The existing Add User later-login limitation remains.

Run the local checks in the existing selected EE (core **2.20.10**, Python
**3.12.15**), with declared collection pins already available from the Hub:

```sh
python3 -m unittest discover -s tests -v
ansible-playbook -i localhost, --syntax-check playbooks/prepare-demo-access.yml
```

Six focused tests execute the actual origin/version/matrix/user/terminal-summary
assertions with synthetic local inputs and prove failed checks stop successor
tasks. They perform no API/SSH/model call. All six and the selected-EE syntax
check passed using existing collections mounted read-only. The actual shared-CA
reader fixture also passed without changing the certificate. Local core 2.16's
eager evaluation is not the selected supported runtime; no fallback was added.
The owning AD Hub requirements explicitly include `ansible.controller` 4.8.11,
`community.general` 13.5.0, `community.libvirt` 2.4.0 and the existing filtering
library 1.1.5 dependency, using the existing certified/community remotes before
project sync. No AAP apply, new source sync or full explicit-job execution was
performed for 0.4.0. Historical twelve-user acceptance is not evidence for the relocated job.

## AD users have no e-mail address (on purpose)

AAP 2.6 and later can attach an AD login to an existing AAP account with the
same e-mail address, which could be a local superuser. The demo AD users are
created without an e-mail attribute, so this cannot happen. Keep it that way
when adding users (decision 2026-12-12).
