# Design decisions history

## Keep transferred TODOs concise — 2026-12-13 14:42 CET

The user requested high-level summaries instead of detailed tracker transfers.
Shorten the added backlog entries to goals, essential constraints and finish
checks. Existing deferrals, access boundaries and acceptance gaps remain.
Documentation only; source version and deployed behavior are unchanged.

Implementation `5fcf8cb88fa8442e04f731400d355cc32f9cd996` matched fresh SSH
remote main; publication receipt recorded 2026-12-13 14:43:30 CET.

## Publish deferred-work documentation — 2026-12-13 14:33:54 CET

Documentation commit `79f040089803758c3d45891d06d010b7ad0e1dec` clarifies the
existing TODO, README and decision history for the self-service portal and two
deferred review campaigns. An ordinary SSH push was followed by an independent
fresh remote lookup: `main` matched that exact commit at the timestamp above.
Source remains 0.5.1. No portal deployment, live campaign or formal review was
performed by this documentation delivery.

## Preserve deferred work in repository TODOs — 2026-12-13 CET

The user requested review of unfinished Beads records, transfer of deferred work
into each owning project's TODOs, and closure only after that transfer. The exact
user decision time is unavailable. Clarify the existing self-service portal
entry (`bead-wd-0gnz.45.4`, agent necessity estimate 6/10) and distinguish this
project's deferred broad repeat-run review (`bead-wd-0gnz.58`, 8/10) from formal
after-rewrite review (`bead-wd-0gnz.60`, 8/10). These are estimates, not new user
priorities. The ordinary AAP UI remains an unaccepted portal substitute.

Record resume conditions and acceptance in the existing TODO rather than rely
on the old tracker or create duplicate tasks. Preserve target/access boundaries,
the first-login limitation, identity/grant preservation and historical evidence.
This documentation transfer changes no source version, portal, runtime or
permission and claims no new deployment, test or formal-review result.

## Publish caller-rationale patch 0.5.1 — 2026-12-13 13:28:02 CET

Patch implementation `49c7a04ded03468dc41e8d2b114ae1ff61fab157` adds source comments, the corrected relative
justification link and patch metadata/documentation. Parsed YAML equality and
Python parsing passed; runtime task behavior is unchanged from the verified
0.5.0 feature. SSH push was independently checked with a fresh remote main
lookup. No live apply or repeated runtime test is claimed for comment-only edits.


## Link supporting-code callers (0.5.1) — 2026-12-13 CET

A focused final instruction check found that the pure-data helper rationale
existed, but its two native filter caller files lacked the required linked
comments. Add those comments and correct the helper-relative README link.
Parsed YAML equality proves runtime task semantics are unchanged. Existing
0.5.0 native test evidence remains applicable; no redundant runtime rerun or
formal-review acceptance is claimed. Implementation/publication reference will
follow the patch commit.


## Publish lifecycle source 0.5.0 — 2026-12-13 13:06:49 CET

Implementation commit `4950537fb90fb57a9a9c011a7cdd8e54a5103785` contains deployment-only VM receipt/shared-consumer
source, meaningful fixture checks, documentation and version metadata. SSH push
was followed by a fresh remote main lookup matching that exact commit. This
supersedes earlier pending publication status. Scoped source verification and
current safety holds remain documented; live combined deployment/removal, full
pinned deployment syntax and formal review acceptance remain unverified.


## 0.5.0 — Lifecycle source delivery metadata — 2026-12-13 13:03:43 CET

Prepare the minor feature version from 0.4.3 to 0.5.0 for the user-authorized
removal/shared-consumer implementation. VERSION remains the authoritative numeric
version. This entry records final source behavior and verification; the earlier
before-code decisions are preserved below.

Add BIOS/UEFI deployment-only DC creation receipts, exact provider/domain and
consumer references, prior-absence/current identity checks and guarded repeats.
Unknown pre-existing DC bootstrap remains blocked. The existing certified AD/
Windows modules and native libvirt interfaces retain operational ownership;
no prior password, membership or certificate state is invented. In-guest data
and snapshots retire with a proven last-consumer created VM, while pre-existing
VMs, separate runtime-created resources and shared images remain preserved.

All 14 focused receipt tests passed in 2.046s on core 2.20.10 / Python 3.12.15.
The changed native capture task file passed focused strict offline production
lint with 0 rule findings. These fixtures do not establish a new LDAPS deployment,
first-login fix or live retirement result. Existing authentication limitations,
protected-input boundaries and deferred reviews remain unchanged.

Publication and live acceptance remain separate from prepared source metadata.
No live action, credential change, model choice or new service is selected.
The coordinating delivery records the actual implementation commit and fresh
remote publication evidence after its serial commit/push; no commit is invented
here. General shared-object usage/version negotiation remains deferred.


## Shared VM producer source verification — 2026-12-13 12:58:10 CET

Implemented the previously approved native provider/domain identity evidence.
The producer reads actual libvirt capabilities host UUID, keeps full creation
proof separate from selected created/reused consumer references, rejects nil or
changed provider identities, and does not upgrade pre-existing/reused resources
to created. References do not authorize unknown guest bootstrap.

All14 focused receipt tests passed in2.046s on core2.20.10/Python3.12.15, including actual provider identity, references, nil/provider mismatch refusal, prior-creation repeats and unknown-controller guards.
Existing strict refusal of unknown pre-existing controller bootstrap remains unchanged. A reference does not supply previous passwords, forest or membership state.

Native producer task lint is focused/offline using existing tooling; source
fixtures substitute external effects and do not establish live deployment or
removal. No provider/guest API call, secret decryption, dependency installation or
Git operation ran. General version negotiation remains deferred. Publication and
actual functional acceptance remain separate; implementation commit references
will be recorded by the coordinated serial delivery.


## Shared VM consumer identity evidence — 2026-12-13 12:32:22 CET

Recorded before producer code changes. The user approved one shared, whole-file
Vault-encrypted VM registry in the existing private AutoDeploy CaC repository,
alongside per-AAP state, with consumers keyed by AAP-instance/project pairs.
Only the last consumer may retire a proven deployment-created VM as a volatile
complete unit. Keep original creation provenance while any consumer remains;
adding a reference cannot turn pre-existing/reused guests into created resources.
Exact original user-message time is unavailable; this is the source record time.

This project supplies actual provider/domain identities for selected created and
reused guests. Read the libvirt capabilities host UUID through existing read-only
virsh because the pinned native libvirt collection lacks that capability. Use
provider UUID plus domain UUID, never a hostname alias, IP or credential field.
Existing exact disk/NIC/NVRAM creation receipts remain authoritative for deletion;
references do not authorize unknown guest mutation or bootstrap. Unknown or
mismatched provider evidence must stop, not be guessed from current aliases.

Reuse existing protected state/CAS/Vault/credential mechanisms. No service, CMDB,
new dependency, helper framework or live target action is authorized by this
producer change. General shared-object versioning remains deferred. Status:
decision documented before implementation; source tests, publication/versioning
and live acceptance will be evidenced separately by the coordinating delivery.



## Deployment-created VMs include volatile workload contents — 2026-12-13 12:15:55 CET

The user explicitly selected retirement of deployment-created VMs as complete
units: “yes, retire them altogether. Workload data is volatile.” This includes
later in-guest application data and snapshots belonging to those VMs. It resolves
the earlier ambiguity about preserving all later workload effects. The exact
user-message time is unavailable; this is the decision recording time.

Pre-existing/reused VMs and separate resources created later by workload jobs
remain outside this removal scope. For example, AutoDeploy-created AAP instances
and an AIOps runtime-created TRA remain preserved. A reused Satellite is not
adopted as deployment-created. VM UUID/provenance checks, shared backing-image
protection and bounded disk/snapshot artifact selection remain mandatory; this
decision grants no blanket deletion by name or label and starts no live cleanup.

Alternative considered: block retirement after later workload state/snapshots.
The user rejected that retention requirement for these volatile owned VM units.
Implementation and source tests must cover the selected whole-VM boundary; live
acceptance and publication remain separately evidenced.

## Deployment-only AD infrastructure receipts — 2026-12-13 11:59:33 CET

Record the user-approved removal boundary before implementation: only
Deploy UseCase-created effects belong to removal. Protected per-instance
receipts stay in private AutoDeploy CaC. AD owns a domain-controller VM and its
in-guest configuration; generic native retirement owns the exact guest/disk/NIC/
DHCP deletion path. This infrastructure playbook creates no separate network,
AAP guest NIC or host service configuration.

Unknown pre-existing domain controllers must be refused in tracked mode before
guest changes. Reverting passwords, membership, forest promotion and certificates
without original secret/configuration baselines would invent previous state.
A complete prior receipt with the exact created UUID and unchanged disk/NIC
identity may authorize a repeat on that already-owned guest. Ordinary untracked
behavior remains compatible. CoP/native modules remain preferred; receipt
comparison is data validation, not a second API client or framework.

The existing shared VM role delegates UEFI NVRAM-path selection to libvirt.
The parent stream selected a first-draft pre-effect refusal for tracked new UEFI
creation instead of selecting another storage architecture. BIOS receipt support
and existing owned-guest repeats can proceed within their recorded provenance.
No live acceptance, secret decryption, publication or removal is claimed.
Implementation commit: pending coordinating publication.

### Explicit UEFI creation-file identity (same source work, time unknown CET)

The initial UEFI refusal above is superseded by the coordinating stream's
concrete requirement to support the configured AD UEFI guest. Existing
`community.libvirt` 2.4.0 supports `boot: uefi` plus
`boot_opts: {nvram: <absolute file>}`. The shared VM role adds an opt-in
`nvram_path` inside its existing VM directory, with absence checks before DHCP
or disk effects. Ordinary calls omit it and retain their prior behavior.
Official [Ansible module documentation](https://docs.ansible.com/projects/ansible/latest/collections/community/libvirt/virt_install_module.html),
[virt-install boot parser](https://github.com/virt-manager/virt-manager/blob/main/virtinst/cli.py)
and [libvirt NVRAM documentation](https://libvirt.org/formatdomain.html#bios-bootloader)
support the selected interface and native template initialization. Existing
native collection command-building and stat/assert fixture checks passed; no
live file creation or VM deployment was performed.

AD source now captures before/applied identities, keeps earliest baseline and
partial created-VM evidence, and requires final LDAPS verification before
completeness. Unknown pre-existing controllers fail before guest changes; exact
complete prior created UUID/disk/NIC/NVRAM/DHCP evidence permits repeat setup.
No external reversal hook is needed because every persistent infrastructure
effect is covered by the created DC's generic retirement receipt. AAP-side
authentication/configuration reversal remains the coordinating CaC lifecycle's
separate responsibility. Source checks are distinct from live acceptance.
Implementation commit: pending coordinating publication.

## Canonical AAP use-case label (0.4.3) — 2026-12-13 10:39:49 CET

The user approved `windows_ad` as the sole project classification on all owned
active job templates, workflow templates where present, and inventories. This
also covers the inert regional identity demo resources in their own organization.
Use the existing CoP label/template definitions. Inventory label lists are
post-dispatch relationship metadata: the pinned inventory role passes explicit
known arguments and ignores this extra field; AutoDeploy owns the generic
association step because the certified inventory module has no labels argument.
No new importer, credential source, template, schedule, VM action, job execution,
RBAC policy or deployment boundary is introduced.

Source checks verify the complete expected label set and compare parsed objects
with label fields removed to preserve all other definitions. These are source
checks, not a live apply/reapply, functional workload test or formal review.
Publication and target readback remain with the coordinating deployment owner.
Label CaC implementation in the private companion: `c6d30e9544a8b8e96f44420762fe60cd34a99cdf`.


Latest label rollout scope: the selected base-configured test AAP only.
Production/main AAP is excluded from all
label mutations; no live application is claimed by this source entry.

## 2026-12-12 (CET): DNS demo prerequisites as TODO, version 0.4.2

User decision 2026-12-12 (CET): document the prerequisites of the DNS
self-healing webinar demo (zone on win-ad, Zabbix server and check, event
route, EDA basics on the main AAP) as a TODO in this repository, because
they depend on win-ad. They were lost in the test hypervisor cleanup of
2026-12-11 and the win-ad rebuild of 2026-12-12.

## 2026-12-12 (CET): deploy target is the main AAP, version 0.4.1

User decisions 2026-12-12 (CET): no separate AD guest AAP. AD and local logins
work side by side in one AAP (AD use case deployed on the main AAP v39, smoke
test passed), so this use case is deployed to AutoDeploy's main AAP (the first
AAP it sets up). This repository stays a separate use case; the Windows
patching use case does not bundle it. README topology and deploy flow updated.

## Move preparation to an explicit AD-owned job — 2026-12-12 17:57 CET documentation

Implementation commit for the source changes in this entry: `1fd4fd18fe1db89a1994939c3e0a3e4a33ee9e37`.

The user corrected the ownership boundary: AutoDeploy installs use-case
configuration and must not run AD preparation or tests automatically. This
supersedes the former content-stage invocation. Exact user-message time is
unavailable. The ordinary Smoke Test remains observational; silently repairing
permissions from that test was excluded.

`playbooks/prepare-demo-access.yml` is exposed through manually launched
**Active Directory - Prepare demo access**. It reads the existing Smoke Test
matrix through certified controller lookup, requires the bound HTTPS origin to
match the native API credential and refuses unverified versions before changes.
Exact reservation, user-preservation and terminal-summary checks are retained;
failure prevents the final full twelve-user test launch.

A native Machine binding reuses the existing shared SSH identity; existing own-
AAP API/demo-user credentials are reused. Nonsecret connection metadata is
rendered during CaC apply from canonical AutoDeploy runtime inventory. Runtime
has no AutoDeploy source or Vault-file dependency. Native credential lifecycle
replaces the old temporary key-copy/cleanup code. No new credential source,
rotation, vendor patch, service restart or live action is selected.

The owning private AD Hub requirements explicitly carry the new controller,
community.general/libvirt pins and the existing filtering-library dependency;
existing remotes are reused instead of relying on an optional earlier use-case
import. No live sync or installation occurred.

Six focused guard tests passed in cached core2.20.10/Python3.12.15, as did the
selected-EE syntax check and unchanged-CA fixture. Bare-image syntax initially
lacked community.libvirt; a bounded rerun used existing installed collections
mounted read-only, with no installation or download. No live AAP apply/job or
full end-to-end migration acceptance occurred. Public/private feature version
remains 0.4.0 for the combined uncommitted delivery; commit not yet assigned.

## Read the shared CA from standard Git inventory (0.4.0) — 2026-12-12 17:45 CET documentation

The user resumed the selected Git-sourced runtime inventory rollout; exact
message time is unavailable. The private AD companion moves runtime values,
hosts and groups to native YAML inventory and represents the SCM source through
existing CaC. This public consumer now reads only
`all.vars.autodeploy_ca_cert` from AutoDeploy's standard inventory, using the
matching private source path. The obsolete named CoP inventory selector is
removed. No certificate, key or protected value is copied into public source.

This is the smallest coordinated compatibility change: retain the existing
CA issuer, native include_vars/copy tasks, VM setup and authentication readiness
workaround. There is no custom inventory plugin, alternate certificate store or
credential-source change. Ordinary AAP objects still use manual apply; regional
RBAC demonstration resources are unaffected.

The native parser/semantic checks and scoped reader verification are development
validation. No new AAP content apply or end-to-end migration was performed; the
prior 0.3.0 twelve-user acceptance remains historical. Public/private source
version 0.4.0 is prepared for coordinated publication; implementation commit is
not yet assigned.

## 2026-12-12 (CET): AD users stay without e-mail, version 0.3.1

User decision 2026-12-12 (CET): no e-mail addresses for the AD demo users for
now. Reason: AAP 2.6+ matches accounts by e-mail on first login, so an AD user
with the e-mail of an existing AAP account (e.g. the local superuser) would be
attached to it; read from the upstream django-ansible-base source, not tested
live. Without e-mail there is nothing to match. Alternative kept for later:
turn the gateway's e-mail matching off. Context: AD now runs on the main AAP
alongside local users (tested on v39, 2026-12-12).

## Reconcile continuation, prior test coverage and deferred work — 2026-12-11 18:17:08 CET

The user authorized documentation-only continuation work on December 11.
This records existing decisions and source-backed deductions, not a new
architecture, runtime authorization or vendor-code selection. The alternative
of storing bulk chat/task history was excluded; owning Git documentation must
explain the project independently.

- AutoDeploy's published full-test record
  `0a80236f32cedaf7bcfec0ab607fc4844a411457` establishes that the December
  8–9 AD 0.2.0 deploy exercised `windows_vm` and the new AD configuration.
  This supersedes the December 8 entry's then-current untested
  infrastructure status. The old two-user smoke needed background
  reconciliation; its eventual success is not cold-login acceptance.
- Current 0.3.0 executable source is
  `ab678e9f07617422a083aa0496bee7d3d4abc279`; the verified outcome history
  is `de6a91014a9750f9dfa040b99b2020a66f10a8f6`. AutoDeploy integration
  `92e8ae6060ccab7f980e4fcda31c07c287e3b24d` supplies the content-stage
  sequence. The existing December 9 verification entry remains the detailed
  authority for its tested scope and preservation evidence, not proof of
  present runtime state or a fresh complete infrastructure rebuild.
- Earlier mapping-delay/first-login race hypotheses are superseded by the
  later controlled native evidence. A cache-after-commit proposal was
  uninstalled diagnostic work; it does not correct gateway push authority.
  The user selected the version-specific deployment workaround, not a
  packaged vendor patch or service restart. The later-user limitation and
  upgrade/removal regression remain necessary.
- Self-service via Automation Portal was deferred on November 23; AAP UI
  alone was not accepted for it. Domain join/Kerberos/compliance remain
  later work. The broad repeat-run campaign (deferred December 4) and formal
  after-rewrite review (deferred December 7) are not completed by the narrow
  repeat and twelve-user checks.
- Shared-role compatibility and generic VM lifecycle are owned by AutoDeploy;
  AD owns its guest/matrix configuration and administration. Keep private
  settings and shared protected-input references in their existing owners.
  Historical tests convey no new target, credential or operational authority.

The old reservation-cleanup TODO is superseded by the completed December 8
shared-role migration; future cleanup still requires current identity evidence.
README and existing TODO were reconciled using accessible actual project
Codex/Claude work and Beads, excluding coordinator relays as independent
proof. This is documentation validation, not a new live test, formal review,
product-fix verification or fresh-agent recovery demonstration.

## win-ad from AutoDeploy's shared windows_vm role, address .30 (0.2.0) — 2026-12-08 13:52 CET

User decisions (2026-12-08 CET, in chat; recorded in AutoDeploy `design_decisions_history.md`, "Shared Windows VM role for all Windows VMs", "Shared VM roles: detailed decisions", "Shared RHEL and Windows VM roles implemented", private "Address plan per project"):
- `playbooks/aap-infra.yml` creates win-ad with AutoDeploy's role `windows_vm` (`include_role` on the hypervisor); the replaced code is deleted: DHCP host entry (`virsh net-update`), `virsh list`, `qemu-img convert`, `virt-install`, and the NIC check of an existing VM (dropped by decision). Rearm only when the role created win-ad (`hostvars['hypervisor'].windows_vm_created`); WinRM port wait, OS check, host name, activation, LDAPS and the forest unchanged. Disk name `<vm_dir>/win-ad.qcow2` unchanged (already `<name>.qcow2`).
- DHCP reservation from this use case's configuration via the role (AutoDeploy removed win-ad from its network configuration). Address plan: Active Directory .30-.39; win-ad moves from `192.168.42.22` to `192.168.42.30` (private 0.2.0: infra configuration, LDAPS authenticator URI, AAP host `win-ad`; Windows patching private 1.7.0: shutdown host `win-ad`). The LDAPS certificate's IP SAN follows from the configuration when it is issued.
Agent choices:
- The role's list entry is built in the playbook from the existing private keys (`ad_infra_vm`, `ad_infra_image`, `ad_infra_network`), so the many `ad_infra_vm.ip` references stay; the private image key `boot: uefi` becomes `uefi: true` (the role's key).
- `community.libvirt` (used only by the role) is not added to `collections/requirements.yml`: the nested deployer run sees AutoDeploy's collections (analysis `vm-roles-analysis/00-overview.md` section C), and adding it would make this use case's hub sync it too.
- The WinRM port wait stays (it covers an existing win-ad; the role waits only for a VM it created).
Verified locally: YAML load; `ansible-playbook --syntax-check` of every playbook in `localhost/ee-proj-aap-cac:2.0.0` (ansible-core 2.20.10) with `ANSIBLE_ROLES_PATH` = AutoDeploy `playbooks/roles` and the pinned collections from Galaxy in a temporary path (the EE lacks ansible.windows, microsoft.ad, community.crypto); the role's list entry and DHCP entry evaluated from the private configuration (`uefi` a boolean, `ip` .30). The `include_role` is dynamic, so the syntax check does not load the role itself.
Not tested (full hardware reset test planned by the user): the role on libvirt, the WinRM login wait by delegation, a rebuild of win-ad at .30 with a new LDAPS certificate. An existing win-ad keeps .22 (the role does not touch defined VMs or their entries) and so no longer matches AAP's configuration once that is applied: rebuild win-ad before or with the next AD deploy.

## AutoDeploy references follow the rename (no NGNG names) — 2026-12-08 05:31 CET

Follows the user-approved AutoDeploy rename: the vault key `vaulted_controller_credentials_hactar_ng_ansible_ngng_ssh_key_data` is now `vaulted_controller_credentials_hypervisor_ssh_key_data` (`playbooks/aap-infra.yml`, README), and the AutoDeploy inventory is named `AutoDeploy` (README, TODO; private v0.1.4 `ba7a063` changes its path and name in `aap-infra/ad-infra.yml`). Reference rename only, no behaviour change. Version 0.1.6. Implementation commit: `b4ffb7b`.
User decision (2026-12-07 evening CET, approved in chat): the AutoDeploy objects lose their NGNG names; "try not to break anything, but don't overengineer; we test later", so a plain atomic rename without transition names or shims.
Status: prepared locally, not pushed; pushed together with the AutoDeploy rename after the live AAP rename (needs per-run user approval).

## How CaC values reach AAP: Git-sourced inventories, manual apply for objects — 2026-12-04 11:47 CET

User decisions (2026-12-04 11:47 CET, recorded in all affected repositories; not yet implemented):
- Format: configuration as plain YAML; each sensitive value as an inline
  `!vault` value (vault IDs unchanged); secrets only in credentials, never in
  inventory variables.
- Inventory values that jobs read come from AAP inventories with a Git source
  on the private repository and "update on launch", so jobs always use current
  Git values without an apply. These values move into standard Ansible
  inventory files.
- AAP objects (job templates, credentials, projects, EDA objects) keep coming
  from a manual CaC apply / deployer run for now; no webhook.
- Prerequisite: state written by jobs leaves the Git-sourced inventories
  (bead-wd-0gnz.50).
Alternatives considered: manual apply only (drift until someone applies),
webhook-triggered apply. Research: CoP aap_configuration_template, Red Hat
"controller config as code pipeline" blog, AAP 2.7 docs (local notes).

## 2026-11-26 (CET): one password for local and domain Administrator, version 0.1.5

User decision 2026-11-26 (CET), bead bead-wd-0gnz.45.14: the win-ad domain
Administrator uses the Windows base image password
(`vaulted_windows_base_image_admin_password`, AutoDeploy vault, the shared
storage). `playbooks/aap-infra.yml` drops the first-run password switch
(`win_ping` probe plus `win_user`) and connects to win-ad with that password
on every run; `vaulted_ad_domain_admin_password` is removed (private
v0.1.3, `8e78b73`: vault and credential "Active Directory Domain Admin").
The DSRM password stays its own vault value. Reason: one Windows
Administrator password for all demo VMs, so one Windows machine credential
serves both use cases (e.g. the shutdown job template of Windows patching).
Implementation commit: `a666874` (0.1.5).

- The coordinator changed the live win-ad (v33 deploy) Administrator
  password to the base image password before this change.
- Not applied: v33 is shut off; the AD CaC (content: credential) is applied
  with the next AD deploy. Verify then that `aap-infra.yml` logs in on a
  fresh and on an existing win-ad, and that "Active Directory - Add User"
  works with the updated credential.

## 2026-11-24 (CET): evaluation rearm of a fresh win-ad, version 0.1.3

User decision 2026-11-24 (CET): rearm every Windows clone right after
cloning. `playbooks/aap-infra.yml` runs `cscript //nologo
C:\Windows\System32\slmgr.vbs /rearm` (`ansible.windows.win_command`,
`changed_when: true`) and then `ansible.windows.win_reboot`, only when win-ad
is not in the hypervisor's pre-creation list of defined VMs (the existing
"already defined" detection). Placed after the WinRM wait and the
Administrator password task (the rearm needs a login), before the OS check,
activation and the forest. Never on reruns: the Server 2025 image has a
rearm count of 1. Mirrors Windows patching `ee6a53d` (v2.1.7).
Implementation commit: `d2a91c2` (0.1.3).

- Not deployed; win-ad on v33 (created by 0.1.2) is not touched and keeps
  its current evaluation. A VM left defined by an earlier failed run is not
  rearmed either.
- Verify at the next fresh AD deploy: the license status after the rearm
  (`slmgr /dlv`, full evaluation period) and that the activation task
  succeeds afterwards.

## 2026-11-24 17:30 (CET): WinRM wait runs locally, version 0.1.2

First deploy on v33 (bead bead-wd-0gnz.45.8): Job 5 — Deploy UseCase AAP
infra failed at "Wait for WinRM": `delegate_to: localhost` connected by SSH,
because the deployer's inventory `localhost,` gives localhost no local
connection. The task now sets `connection: local` (tested locally: fails
without, passes with). The VM and the DHCP host entry were already created.
Agent fix under the deploy go-ahead. Commit: `ce42f85` (0.1.2).

## 2026-11-24 16:57 (CET): DNS monitoring tests stay a separate use case

User decision 2026-11-24 (CET): "keep the usecases apart". DNS tests for
monitoring may use the DNS Server role on win-ad (installed with the forest,
`install_dns: true`), but they are not part of this use case. No code here
creates their zone, records or service stops. Agent proposal discussed before
the decision: a separate zone under the reserved `.test` domain, managed with
`community.windows.win_dns_zone`/`win_dns_record`. Rationale (inference, not
tested): AAP reaches the domain controller by IP address, so a stopped DNS
service does not break AAP logins; AD deploy or administration jobs should not
run while DNS is stopped. Both use cases run at separate times. No code change.

## 2026-11-24 (CET): no copied secrets, version 0.1.1

User decision 2026-11-24 (CET): "don't copy". The AutoDeploy private
repository is the shared storage for values several use cases need; use case
vaults hold no copies of them. Implementation `262ef48` (0.1.1), private
`453c2ff` (0.1.1), AutoDeploy private `4b1c9ed` (0.4.2).

- `playbooks/aap-infra.yml` reads the SSH key of the automation account
  (`vaulted_controller_credentials_hactar_ng_ansible_ngng_ssh_key_data`) and
  the base image's Administrator password
  (`vaulted_windows_base_image_admin_password`, new in the AutoDeploy vault,
  a property of the base images AutoDeploy downloads) from the AutoDeploy
  vault it already loads as `autodeploy_vault`.
- The copies `vaulted_ad_hypervisor_ssh_key_data` and
  `vaulted_ad_image_admin_password` are removed from the private vault. This
  supersedes the 0.1.0 agent choice to copy them.
- Not deployed. The next deploy must show the infra node reaching the
  hypervisor with the AutoDeploy key and, on a new win-ad, the first
  Administrator login with the AutoDeploy base image password.

## 2026-11-24 (CET): first implementation, version 0.1.0

User go-ahead 2026-11-24 13:05 CET (bead-wd-0gnz.45.7): code only, commit and
push; no deploy, no AAP jobs, no hosts touched. Implementation commit
`eca35c1`; private repository 0.1.0 alongside.

### User decisions (binding, bead-wd-0gnz.45 notes and the go-ahead)

- Own catalog entry "Active Directory" in the AutoDeploy deployer; the
  deployer's infra node creates win-ad (as in Windows patching); the use case
  is deployed onto its own AutoDeploy AAP, so config and content target that
  AAP.
- LDAPS kept; the win-ad certificate is signed by the shared AutoDeploy CA.
- 2026-11-24: no copy of the AutoDeploy CA in the AD repositories. The
  AutoDeploy private repository is the shared storage; the deployer passes
  its checkout as `autodeploy_secrets_dir` (AutoDeploy `944a138`, v0.5.0) and
  this playbook reads the key from its vault and the certificate from the
  AutoDeploy-NGNG inventory file. (Superseded intermediate instruction the
  same day: two CA file paths from the deployer; never implemented.)
- No full Windows Update on win-ad, activation kept; AD objects via native
  `microsoft.ad.ou/group/user`; old country matrix kept; retired users,
  migration preview and the Python verifier dropped; native `uri` smoke
  tests; self-service portal deferred.

### Agent choices

- win-ad's fixed address and MAC: below the DHCP range of the management
  network, next to the Windows patching entries (values in the private
  repository). The old AD reservation in the AutoDeploy hypervisor
  configuration is left to AutoDeploy (TODO).
- Activation directly over the management network's NAT (win-ad lives
  there), so no temporary activation NIC as in Windows patching.
- Administrator password: the base image's password is used once to set the
  domain Administrator password; later runs log in with that directly
  (`win_ping` with `ignore_unreachable` decides). The base image password and
  the hypervisor SSH key are copies of the Windows patching vault values in
  the AD vault (use case secrets, as Windows patching keeps its own copies).
- The LDAPS certificate is issued only when win-ad does not already serve a
  certificate the AutoDeploy CA verifies (`community.crypto.get_certificate`),
  so reruns keep the certificate; imported before the forest is created, so
  AD DS loads it at the promotion reboot; on an existing forest a new
  certificate triggers one reboot. IP SAN because AAP connects by address
  (no dependency on DNS).
- CA certificate read with `include_vars` (name-scoped), not
  `lookup + from_yaml`: tested in the deployer EE `ee-proj-aap-cac` 2.0.0
  (ansible-core 2.20.10), `from_yaml` fails on the file's `!unsafe` tags,
  `include_vars` works and leaves the file's other templates unevaluated.
  The CA key is passed as content (`ownca_privatekey_content`), never written
  to disk.
- Local test (no hosts): the localhost plays of `aap-infra.yml` ran in the
  deployer EE with a throwaway CA in a fake AutoDeploy checkout; the issued
  certificate verifies against that CA with the expected subject, SAN, key
  usage and EKU. It found that `include_vars dir` fails on
  `aap-infra/README.md` (fixed: `ignore_unknown_extensions`).
- `no_log` only where a module does not mask the secret itself (the
  `microsoft.ad`/`win_user`/`win_certificate_store` password options are
  `no_log` in their argument specs, so those tasks stay visible).
- Job templates: the 10 mock templates in the regional organization; the
  smoke test and **Active Directory - Add User** (demo part 2, survey
  user/country/role) in organization Default with an admin project. No
  workflow: deploy = infra + config + content already leaves the demo ready;
  the smoke test is one job.
- Custom view-only role definitions (`<prefix> <type> Reader`) for the
  reader teams and managed definitions for executor/admin, as in the old
  design; applied through the CoP `gateway_role_definitions` and
  `gateway_role_team_assignments` (the `ansible.platform` modules route
  `awx.*` types to Controller). The deployer does not dispatch them yet (open
  point, TODO).
- Smoke test signs in with HTTP basic authentication against
  `/api/controller/v2/job_templates/` (filtered to the regional
  organization) as the DK reader and the NZ executor; the AAP URL is
  evaluated from the deployer's `usecase_target_aap_fqdn` when the content is
  applied.

## 2026-11-23 (CET): split out of disconnected-windows-patching, version 0.0.1

The AD/AAP extension was developed in `kvegh/disconnected-windows-patching`.
Its last state with the AD code in place is commit `a382307` (v1.3.1); commit
`60829ee` (v2.0.0) moved it to that repository's `archive/` (AD parts:
`create_active_directory_vm.yml`, `prepare_active_directory_guest.yml`,
`deploy_active_directory.yml`, `configure_active_directory_ldaps.yml`,
`configure_aap_ad_regions.yml`, `tasks/configure_aap_ad_*.yml`,
`mock_regional_job.yml`, `docs/active-directory-demo-guide.md`,
`docs/active-directory-demo-quickstart.md` and the AD entries of
`archive/design_decisions_history.md`). The old code is reference only;
nothing is copied. Decisions tracked in bead-wd-0gnz.45.

### User decisions

- 20:49 Scope: AD login to AAP (AD group -> AAP team) and AD user/group
  administration from AAP. Self-service deferred (portal, bead-wd-0gnz.45.4);
  domain join, Kerberos and compliance later.
- 21:13 Keep the old country matrix: 12 users (DK/NO/NZ/HU x
  reader/executor/admin), 24 groups (GG people + DL access), 5 resource sets
  (DK-local, NO-local, DK-EU-approved, NO-EU-approved, NZ-local), each with
  inventory, host, credential, project and 2 inert mock job templates; EU
  access = DK + NO + HU.
- 21:18 Keep LDAPS (not plain LDAP).
- 21:19 The domain controller's LDAPS certificate is signed by the shared
  AutoDeploy CA, which AAP already trusts through the installer
  (`ca_tls_cert`); no SSH/container trust changes (old gateway trust
  playbook dropped). To verify at the first deploy.
- 21:20 No full Windows Update on the domain controller for now; activation
  kept. Add updates back if problems trace back to them (documented tradeoff).
- 21:21 AD objects via native `microsoft.ad.ou/group/user` instead of the
  old PowerShell identity script ("native ansible is always better").
- 21:22 Drop the old AAP access verifier playbook and Python verifier.
- 21:23 Native `uri` smoke tests approved (log in as 1-2 AD users, compare
  visible job templates). Drop retired users/groups and the migration
  preview.
- 21:25 First: AD stays in the Windows repositories as a second workflow.
  21:28 Superseded: AD/AAP becomes its own use case with the repository pair
  `kvegh/AAP-ActiveDirectory` (public) and `kvegh/AAP-ActiveDirectory-secrets`
  (private); start moving AD/AAP there.

### Agent choices

- 21:23 The regional organization gets the hub Galaxy credentials through
  `ansible.controller.organization` (`galaxy_credentials`) instead of the old
  `uri` reads, because the regional projects sync a repository with
  `collections/requirements.yml`.
- Scaffold first, playbooks after the open decisions (who creates the domain
  controller and the AD AAP, where the AD AAP runs, AutoDeploy multi-AAP
  bead-wd-0gnz.42).
- Readable resource set names (`DK-local`, ...) also as configuration keys
  (old compact keys such as `DKlocal` dropped).
- One shared, randomly generated password for the 12 demo users (one secret
  for the presenter), see the private repository.

## 2026-12-09 16:20:11 CET — Diagnose permanent AD propagation and close the test gap

The user explicitly requested a permanent correction after the manual native
reconciliation repair. Do not call another manual sync or a broader baseline
test a permanent fix. The old smoke test covered only two already-working
accounts, so expand its existing native YAML to every configured user, exact
team/resource visibility and reader/executor/admin capabilities. Existing URI
calls are retained because management modules do not expose these end-user
gateway/controller responses. No framework, scheduler, service, dependency,
credential source or access policy is added.

Work is isolated at published 0.2.0; another worker's unpublished 0.3.0 changes
remain untouched. Working patch 0.2.1 contains the regression expansion only
so far. YAML lint and syntax of both test files pass on existing core 2.20.10.
Implementation commit, deployed regression and permanent propagation correction
remain pending. Native diagnosis confirms a working 900-second reconciliation
fallback and correct current JWT configuration, so guessing a new timer or
vendor patch is not justified. A controlled temporary read-only identity test
was proposed for first-login plus membership grant/removal and cleanup; native
user approval is pending. No identity or membership changes are made while
that decision is pending.

## 2026-12-09 — First-login cache defect confirmed; native correction remains a proposal

The user approved controlled testing at 18:20:52 CET. Four controlled temporary
identity trials reproduced or isolated the first-login failure. The decisive
snapshot at 19:56:08 CET showed no controller user record but a cached full
permissions hash after a denied permission-push request. Removing only that
test user's stale cache entry allowed normal first login to show the expected
reader resources immediately. The native reconciliation command was not used
for this confirmation. All temporary identities were subsequently removed from
AD and both AAP services.

The earlier hypothesis of an AD mapping delay is superseded by this evidence.
The gateway mappings were committed and correct. Installed controller atomic
request handling rolls back permission failures; the native cache currently
publishes a success hash before database commit. Earlier source-only request
tests had reverse-sync suppression and rollback, so those tests alone did not
identify the cause.

An explicitly uninstalled native cache proposal defers publication with Django
transaction.on_commit. Five isolated transaction checks and independent source
review passed. This is diagnostic validation, not live verification or a
selected deployment architecture. The gateway's rejected permission push is a
separate unresolved defect. No vendor patch, service restart, additional timer,
package installation or weaker permission check was selected or performed.

The proposed demo readiness sequence is authenticate demo users, run native
reconciliation, then test access. It cannot cover arbitrary future first users
and has not been approved or adopted. A native package correction has a vendor
maintenance tradeoff and needs the user's deployment/ownership decision before
implementation. A supported vendor fix remains preferable when verified.

Working regression version 0.2.1 remains isolated and unpublished. Original
unpublished 0.3.0 work remains untouched. Permanent implementation, deployment,
verification and fix commit IDs remain pending; no acceptance is claimed.

## 2026-12-09 22:41:23 CET — Adopt the version-specific AD deployment workaround

The user explicitly authorized documentation, implementation and testing of a
temporary workaround for the verified affected AAP version, and required the AD
deployment use case to use it. This supersedes the earlier pending status for
the demo preparation option. The uninstalled vendor-code proposal remains
unselected; no packaged-code patch or restart is part of this solution.

Use the existing content stage to authenticate the configured users, run native
reconciliation only for AAP2.7/controller4.8.14, then require the expanded
12-user access smoke test. Other known versions still run the smoke test; no
fixed future version is assumed. The limitation for additional first-time users
is explicit. This keeps native permissions and existing credentials and avoids
a new service, timer or manually duplicated role assignments. Version0.3.0
extends published0.2.0; unrelated unpublished0.3.0 work remains untouched in
its original checkout. Implementation commit and live evidence follow after
verification; this entry alone does not claim deployed success.

Implementation references: public AD `ab678e9f07617422a083aa0496bee7d3d4abc279`;
private AD CaC `b5a0766`; AutoDeploy integration `92e8ae6060ccab7f980e4fcda31c07c287e3b24d`.
The observed controller DAB build was2.7.20261116; the runtime guard uses the
reported gateway/controller API versions, not an inferred DAB version.

## 2026-12-09 23:09:03 CET — Verify the deployed AD readiness workaround

Two normal AD content deployments and both expanded 12-user smoke jobs passed
on AAP 2.7/controller 4.8.14 with Python 3.12.15/core 2.20.10 in the existing
immutable EE. A separately owned first-login reader had no controller record
after gateway authentication. The integrated reconciliation completed before
the periodic fallback, and its exact scoped access then passed eight API checks.

The unchanged repeat preserved all identity and role-assignment IDs in both
components. The temporary identity was removed from AD, gateway and controller;
the original identities, resources and grants were preserved. Transient job
history, project synchronization and temporary-key tasks are expected changes.

The tested executable revisions are AD `ab678e9` and AutoDeploy `92e8ae6`,
with private AD smoke inputs `b5a0766`. Later documentation commits do not
change that tested behavior. This acceptance covers the content stage with
working infrastructure/configuration, not a fresh infrastructure rebuild or
a formal full-project audit. No vendor files, service restarts, new timer,
credential source or permission policy were changed. The upstream first-login
bug and the limitation for later users remain as documented.
