# TODO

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
- **Self-service portal** for password reset/unlock: Automation Portal is
  deferred (bead-wd-0gnz.45.4); the ordinary AAP UI was not accepted as a
  substitute.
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
- **Broad repeat-run campaign and formal after-rewrite review** remain
  deferred; the verified narrow repeat does not complete either campaign.
