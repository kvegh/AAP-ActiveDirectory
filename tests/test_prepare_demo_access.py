"""Exercise the explicit preparation guards with local Ansible, never live APIs.

Run inside the existing selected EE; all values are synthetic. These fixtures
execute the actual YAML assertions and verify that failures stop later tasks.
"""

import copy
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
PLAY = yaml.safe_load((ROOT / "playbooks/prepare-demo-access.yml").read_text())[0]
TASKS = PLAY["tasks"][0]["block"]


def named(name):
    return copy.deepcopy(next(task for task in TASKS if task["name"] == name))


class PrepareDemoAccessGuards(unittest.TestCase):
    def run_guard(self, task, variables, succeeds):
        with tempfile.TemporaryDirectory(prefix="ad-guard-") as temporary:
            temporary = Path(temporary)
            marker = temporary / "successor-ran"
            playbook = [{
                "name": "Exercise the actual preparation guard locally",
                "hosts": "localhost",
                "connection": "local",
                "gather_facts": False,
                "vars": variables,
                "tasks": [task, {
                    "name": "Record that a successor was reached",
                    "ansible.builtin.copy": {
                        "content": "reached\n", "dest": str(marker), "mode": "0600"
                    },
                }],
            }]
            source = temporary / "guard.yml"
            source.write_text(yaml.safe_dump(playbook, sort_keys=False))
            environment = dict(os.environ, ANSIBLE_LOCAL_TEMP=str(temporary / "local"))
            result = subprocess.run(
                ["ansible-playbook", "-i", "localhost,", str(source)],
                env=environment, text=True, capture_output=True, check=False,
            )
            self.assertEqual(result.returncode == 0, succeeds, result.stdout + result.stderr)
            self.assertEqual(marker.exists(), succeeds)

    def test_api_origin_must_match_fixed_target_before_remote_work(self):
        values = {
            "ad_prepare_aap_url": "https://aap.example.invalid",
            "ad_prepare_credential_host": "https://aap.example.invalid/",
            "ad_prepare_aap_token": "synthetic-token",
            "ad_prepare_target_aap": "aap-test",
            "ad_prepare_connection": {
                "hypervisor_host": "hypervisor.example.invalid",
                "hypervisor_port": 22,
                "automation_user": "automation",
                "aap_install_user": "service",
                "network": "test-network",
            },
        }
        task = named("Require the bound target and matching native API credential")
        self.run_guard(task, values, True)
        for origin in ("http://aap.example.invalid", "https://other.example.invalid"):
            with self.subTest(origin=origin):
                wrong = dict(values, ad_prepare_credential_host=origin)
                self.run_guard(task, wrong, False)
        self.assertLess(
            TASKS.index(next(t for t in TASKS if t["name"] == task["name"])),
            next(i for i, t in enumerate(TASKS) if "ansible.builtin.add_host" in t),
        )

    def test_component_reads_are_get_only_and_unknown_versions_are_refused(self):
        read = named("Read the target component versions")["ansible.builtin.uri"]
        self.assertEqual(read.get("method", "GET"), "GET")
        self.assertTrue(read["validate_certs"])
        guard = named("Require the verified affected AAP component versions")
        for gateway, controller, passes in (
            ("2.7", "4.8.14", True),
            ("2.8", "4.8.14", False),
            ("2.7", "unknown", False),
            ("", "4.8.14", False),
        ):
            with self.subTest(gateway=gateway, controller=controller):
                self.run_guard(guard, {"ad_prepare_versions": {"results": [
                    {"json": {"version": gateway}}, {"json": {"version": controller}}
                ]}}, passes)

    def test_orphan_controller_identity_refuses_reconciliation(self):
        task = named("Refuse controller users absent from gateway")
        values = {"ad_prepare_users": {"results": [
            {"json": {"results": [{"username": "existing"}]}},
            {"json": {"results": [{"username": "existing"}]}},
        ]}}
        self.run_guard(task, values, True)
        values["ad_prepare_users"]["results"][1]["json"]["results"].append(
            {"username": "unexplained-controller-only"}
        )
        self.run_guard(task, values, False)

    def test_zero_exit_without_complete_error_free_summary_stops_successor(self):
        task = named("Require a successful terminal native assignment summary")
        success = (
            "Processed 1 | users\nProcessed 1 | teams\nProcessed 1 | organizations\n"
            "Assignment sync completed: Created 0 | Deleted 0 | Errors 0\n"
            "----- RESOURCE SYNC FINISHED -----\n"
        )
        for code, output, error, passes in (
            (0, success, "", True),
            (1, success, "", False),
            (0, "Processed 1 | users\n", "", False),
            (0, success.replace("Errors 0", "Errors 1"), "", False),
            (0, success, "sync failed", False),
        ):
            with self.subTest(code=code, passes=passes, output_length=len(output)):
                self.run_guard(task, {"ad_prepare_sync": {
                    "rc": code, "stdout": output, "stderr": error
                }}, passes)

    def test_matrix_requires_twelve_distinct_users_of_observational_job(self):
        task = named("Require the complete existing twelve-user functional test")
        values = {
            "ad_prepare_aap_url": "https://aap.example.invalid",
            "ad_prepare_smoke_definition": {
                "name": "Active Directory - Smoke Test",
                "playbook": "playbooks/smoke-test.yml",
                "summary_fields": {
                    "project": {"name": "Active Directory"},
                    "inventory": {"name": "Active Directory"},
                },
                "timeout": 300,
            },
            "ad_prepare_smoke_vars": {
                "ad_smoke_aap_url": "https://aap.example.invalid",
                "ad_smoke_users": [{"username": "test-user-" + str(n)} for n in range(12)],
            },
        }
        self.run_guard(task, values, True)
        values["ad_prepare_smoke_vars"]["ad_smoke_users"][-1] = {"username": "test-user-0"}
        self.run_guard(task, values, False)

    def test_smoke_test_remains_observational_and_job_has_no_repo_dependency(self):
        smoke = (ROOT / "playbooks/smoke-test.yml").read_text()
        self.assertNotIn("prepare-demo-access", smoke)
        self.assertNotIn("resource_sync", smoke)
        text = (ROOT / "playbooks/prepare-demo-access.yml").read_text()
        for forbidden in ("usecase_ad_", "cac_scratch", "autodeploy_secrets_dir", "vaulted_", "ssh_key_data"):
            self.assertNotIn(forbidden, text)
        command = named("Reconcile the native controller resources and assignments")
        self.assertFalse(command["failed_when"])
        self.assertTrue(PLAY["no_log"])
        self.assertTrue(PLAY["tasks"][0]["rescue"])
        launch = named("Run the existing full AD functional test")["ansible.controller.job_launch"]
        self.assertTrue(launch["wait"])
        self.assertTrue(launch["validate_certs"])


if __name__ == "__main__":
    unittest.main()
