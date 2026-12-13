# TODO

Deferred summaries; resume only with user direction. Scores are agent estimates.

- **First deploy verified** (v33, 2026-11-24, Workflow 6 and Job 22 — Active
  Directory - Smoke Test): the deployer applies the role definitions and the
  75 team role assignments (AutoDeploy v0.6.0); the gateway verifies LDAPS
  with the installer's CA; basic authentication works for LDAP users;
  `microsoft.ad` 1.12.1 syncs from `rh-certified`; WinRM from the AAP VM's
  DHCP address works; the job EE reaches the AAP's public name.
  Gap: the infra node installs `community.crypto` (not certified, no
  certified module issues certificates from an own CA) and, as the deployer
  EE lacks them, also `ansible.windows`/`microsoft.ad` from Galaxy.
- **Shared provisioning ownership**: the December 8 migration moved the
  AD reservation into this use case's private VM configuration and the
  December 8–9 rebuild exercised it. The former AutoDeploy reservation
  cleanup note is historical; inspect actual current identity/configuration
  before any further cleanup, rather than replaying that old instruction.
- **Self-service portal** (`bead-wd-0gnz.45.4`, **6/10**): deliver password
  reset/unlock through Automation Portal after prerequisite review. Verify
  scoped user access and preserve unrelated accounts; the ordinary AAP UI is
  not the selected substitute. Portal deployment remains deferred.
- **Later**: domain join of managed servers, Kerberos/WinRM with domain
  accounts, compliance checks; destroy job for win-ad.
- **Windows Update on the domain controller**: off for now; add `win_updates`
  back if AD/LDAPS problems trace back to missing updates.
- **Acceptance boundaries**: the December 8–9 shared-role infra rebuild
  passed with 0.2.0; the December 9 0.3.0 readiness sequence passed two normal
  content runs and both twelve-user access tests, with owned cold-user proof,
  identity/grant preservation and cleanup. This supersedes the old two-user
  test as current access coverage. A fresh complete 0.3.0 infra rebuild and a
  vendor first-login fix remain unverified. Keep the README's later-user
  limitation and removal regression.
- **Repeat-run review** (`bead-wd-0gnz.58`, **8/10**): on authorized targets,
  run the agreed operation twice, fix unexpected repeat changes and record
  outcomes. Preserve identities, grants and the first-login removal regression;
  earlier narrow tests do not complete this deferred campaign.
- **Formal after-rewrite review** (`bead-wd-0gnz.60`, **8/10**): agree scope
  on resumption, apply the current full [review policy](https://github.com/kvegh/Agent_generated_code_review/blob/main/README.md),
  and publish dated findings, fixes and verification gaps. Existing development
  checks do not establish formal acceptance.

- **DNS self-healing demo prerequisites** (webinar demo: Zabbix detects that
  DNS on win-ad fails, EDA reacts, AAP restarts the DNS service; playbook,
  rulebook and activation are built live). Before the next run of that demo:
  - DNS zone `server.lab` with the A record `dnshost` on win-ad (lost when
    win-ad was rebuilt on 2026-12-12).
  - A Zabbix server on the test hypervisor (retired 2026-12-11), with a host,
    a `net.dns` lookup check of `dnshost.server.lab` against win-ad, a trigger
    whose name contains "DNS", and an action plus media type that send the
    event to the main AAP's EDA event stream.
  - Zabbix must reach the main AAP by its public name (should work since the
    internal hypervisor firewall block was removed, AutoDeploy 0.30.0; not
    tested).
  - On the main AAP: an EDA event stream, a decision environment and an EDA
    credential that can launch job templates.
  - Check that the AD use case's inventory "Active Directory" (win-ad) and
    credential "Active Directory Domain Admin" serve as target and login for
    the DNS restart job template.

