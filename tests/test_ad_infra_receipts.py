"""Offline deployment receipt guards; no credentials, VM or API access."""

import copy
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from ansible.errors import AnsibleFilterError
import yaml

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('ad_receipts', ROOT / 'playbooks/filter_plugins/ad_infra_receipts.py')
RECEIPTS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RECEIPTS)
PROVIDER_UUID = '99999999-1111-4222-8333-444444444444'
CAPABILITIES = '<capabilities><host><uuid>' + PROVIDER_UUID + '</uuid></host></capabilities>'
IDENTIFIER = 'aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee'
MAC = '52:54:00:11:22:33'


def definition(uefi=True):
    return {'name': 'example-dc', 'disk': '/opt/vms/example-dc.qcow2',
            'nvram': '/opt/vms/example-dc.nvram', 'uefi': uefi, 'mac': MAC,
            'network': 'management', 'ip': '192.0.2.10'}


def domain(uefi=True, identifier=IDENTIFIER):
    nvram = '<nvram>/opt/vms/example-dc.nvram</nvram>' if uefi else ''
    return ("<domain><name>example-dc</name><uuid>" + identifier + '</uuid><os>' + nvram +
            "</os><devices><disk type='file' device='disk'><source file='/opt/vms/example-dc.qcow2'/></disk>"
            "<interface type='network'><source network='management'/><mac address='" + MAC + "'/></interface>"
            '</devices></domain>')


def network(applied=False):
    row = "<host mac='" + MAC + "' ip='192.0.2.10' name='example-dc'/>" if applied else ''
    return '<network><name>management</name><ip><dhcp>' + row + '</dhcp></ip></network>'


def snapshot(applied=False, uefi=True, provider_uuid=PROVIDER_UUID):
    return RECEIPTS.normalize({'capabilities_xml': CAPABILITIES.replace(PROVIDER_UUID, provider_uuid), 'exists': applied, 'domain_xml': domain(uefi) if applied else '',
        'domain_config_xml': domain(uefi) if applied else '',
        'disk_stat': {'exists': applied, 'isreg': applied, 'islnk': False},
        'nvram_stat': {'exists': applied and uefi, 'isreg': applied and uefi, 'islnk': False},
        'network_xml': network(applied), 'network_config_xml': network(applied)})


def complete(uefi=True):
    return RECEIPTS.finish({}, snapshot(uefi=uefi), snapshot(True, uefi), definition(uefi),
                           ['example-dc'], 'example-aap', True)


class AdInfraReceiptTests(unittest.TestCase):
    def test_created_uefi_receipt_records_actual_identity_and_no_uncovered_effects(self):
        result = complete()
        self.assertTrue(result['complete'])
        self.assertTrue(result['effects_complete'])
        self.assertEqual(result['created_vms'][0]['uuid'], IDENTIFIER)
        self.assertEqual(result['created_vms'][0]['nvram'], definition()['nvram'])
        self.assertEqual(result['external_effects'], [])
        self.assertEqual(result['hooks'], {})
        self.assertFalse(result['deployment_baseline']['exists'])

    def test_actual_provider_and_reference_evidence_preserve_created_provenance(self):
        result = complete()
        self.assertEqual(result['provider_uuid'], PROVIDER_UUID)
        self.assertEqual(result['created_vms'][0]['provider_uuid'], PROVIDER_UUID)
        self.assertEqual(result['referenced_vms'][0]['provider_uuid'], PROVIDER_UUID)
        self.assertEqual(result['referenced_vms'][0]['uuid'], IDENTIFIER)
        self.assertTrue(result['referenced_vms'][0]['created_by_deploy_usecase'])
        pending = RECEIPTS.start(result, snapshot(True), definition(), 'example-aap')
        self.assertEqual(pending['referenced_vms'], result['referenced_vms'])

    def test_nil_provider_and_domain_uuid_are_rejected(self):
        nil = '00000000-0000-0000-0000-000000000000'
        with self.assertRaisesRegex(AnsibleFilterError, 'nonzero'):
            snapshot(provider_uuid=nil)
        with self.assertRaisesRegex(AnsibleFilterError, 'nonzero'):
            RECEIPTS.domain(domain(identifier=nil))

    def test_provider_change_blocks_repeat_and_completion(self):
        old, current = complete(), snapshot(True)
        current['provider_uuid'] = '88888888-1111-4222-8333-444444444444'
        with self.assertRaisesRegex(AnsibleFilterError, 'provider'):
            RECEIPTS.start(old, current, definition(), 'example-aap')
        with self.assertRaisesRegex(AnsibleFilterError, 'provider'):
            RECEIPTS.finish({}, snapshot(), current, definition(), ['example-dc'], 'example-aap', True)

    def test_bios_does_not_invent_nvram_ownership(self):
        self.assertNotIn('nvram', complete(False)['created_vms'][0])

    def test_unknown_preexisting_dc_fails_before_guest_changes(self):
        with self.assertRaisesRegex(AnsibleFilterError, 'unknown pre-existing'):
            RECEIPTS.start({}, snapshot(True), definition(), 'example-aap')

    def test_repeat_requires_exact_prior_created_identity_and_keeps_earliest_baseline(self):
        old = json.loads(json.dumps(complete()))
        old.update({'instance_key': 'example-aap', 'project_label': 'windows_ad'})
        repeat = RECEIPTS.finish(old, snapshot(True), snapshot(True), definition(), [], 'example-aap', True)
        self.assertEqual(repeat['deployment_baseline'], old['deployment_baseline'])
        self.assertEqual(repeat['created_vms'], old['created_vms'])
        current = snapshot(True)
        current['domain']['uuid'] = '11111111-2222-3333-4444-555555555555'
        with self.assertRaisesRegex(AnsibleFilterError, 'replacement UUID'):
            RECEIPTS.start(old, current, definition(), 'example-aap')
        old['instance_key'] = 'another-aap'
        with self.assertRaisesRegex(AnsibleFilterError, 'another instance'):
            RECEIPTS.start(old, snapshot(True), definition(), 'example-aap')

    def test_orphan_disk_nvram_and_dhcp_collisions_refuse_before_effects(self):
        for field in ['disk_stat', 'nvram_stat']:
            before = snapshot()
            before[field]['exists'] = True
            with self.assertRaises(AnsibleFilterError):
                RECEIPTS.start({}, before, definition(), 'example-aap')
        for key in ['network', 'network_config']:
            for attribute in ['mac', 'ip']:
                before = snapshot()
                row = {'mac': '52:54:00:aa:bb:cc', 'ip': '192.0.2.90'}
                row[attribute] = definition()[attribute]
                before[key]['hosts'].append([list(item) for item in row.items()])
                with self.assertRaisesRegex(AnsibleFilterError, 'DHCP MAC/IP'):
                    RECEIPTS.start({}, before, definition(), 'example-aap')

    def test_changed_file_or_actual_nvram_path_cannot_be_recorded(self):
        for field in ['disk_stat', 'nvram_stat']:
            applied = snapshot(True)
            applied[field]['islnk'] = True
            with self.assertRaisesRegex(AnsibleFilterError, 'not regular'):
                RECEIPTS.finish({}, snapshot(), applied, definition(), ['example-dc'], 'example-aap', True)
        applied = snapshot(True)
        applied['domain']['nvram'] = '/opt/vms/preexisting.nvram'
        with self.assertRaisesRegex(AnsibleFilterError, 'NVRAM path'):
            RECEIPTS.finish({}, snapshot(), applied, definition(), ['example-dc'], 'example-aap', True)

    def test_partial_receipt_is_never_complete_or_accepted_as_repeat(self):
        partial = RECEIPTS.finish({}, snapshot(), snapshot(True), definition(), ['example-dc'], 'example-aap')
        self.assertEqual(partial['created_vms'][0]['uuid'], IDENTIFIER)
        self.assertFalse(partial['complete'])
        self.assertFalse(partial['effects_complete'])
        with self.assertRaisesRegex(AnsibleFilterError, 'partial'):
            RECEIPTS.start(partial, snapshot(True), definition(), 'example-aap')

    def test_shared_network_structure_and_foreign_reservations_are_preserved(self):
        applied = snapshot(True)
        applied['network']['structure'][1].append(['changed', 'yes'])
        with self.assertRaisesRegex(AnsibleFilterError, 'network definition changed'):
            RECEIPTS.finish({}, snapshot(), applied, definition(), ['example-dc'], 'example-aap', True)
        before = snapshot()
        before['network']['hosts'].append([['mac', '52:54:00:aa:bb:cc'], ['ip', '192.0.2.90']])
        with self.assertRaisesRegex(AnsibleFilterError, 'reservation changed'):
            RECEIPTS.finish({}, before, snapshot(True), definition(), ['example-dc'], 'example-aap', True)

    def test_file_backed_nvram_source_is_supported_and_other_storage_refused(self):
        xml = domain().replace('<nvram>/opt/vms/example-dc.nvram</nvram>',
            "<nvram type='file'><source file='/opt/vms/example-dc.nvram'/></nvram>")
        self.assertEqual(RECEIPTS.domain(xml)['nvram'], definition()['nvram'])
        with self.assertRaisesRegex(AnsibleFilterError, 'file-backed DC NVRAM'):
            RECEIPTS.domain(xml.replace("type='file'><source", "type='block'><source"))

    def test_native_capture_and_prior_receipt_loading_use_real_expressions(self):
        plays = yaml.safe_load((ROOT / 'playbooks/aap-infra.yml').read_text())
        context_tasks = plays[0]['tasks']
        previous_tasks = [task for task in context_tasks if task['name'] in [
            'Load the previous complete-or-partial owning receipt when passed',
            'Select the loaded prior receipt without fact-precedence shadowing']]
        capture = yaml.safe_load((ROOT / 'playbooks/tasks/ad-infra-receipt-capture.yml').read_text())[-1]
        fixture = {'ad_infra_vm': {'name': 'example-dc'}}
        variables = {'ad_receipt_capabilities': {'stdout': CAPABILITIES}, 'infra': fixture, 'ad_receipt_domains': {'list_vms': []},
            'ad_receipt_domain': {}, 'ad_receipt_domain_config': {},
            'ad_receipt_disk': {'stat': {'exists': False}}, 'ad_receipt_nvram': {'stat': {'exists': False}},
            'ad_receipt_network': {'get_xml': network()}, 'ad_receipt_network_config': {'stdout': network()}}
        with tempfile.TemporaryDirectory() as directory:
            prior = Path(directory) / 'prior.json'
            prior.write_text(json.dumps(complete()))
            variables.update({'usecase_infra_receipt_file': str(Path(directory) / 'output.json'),
                              'usecase_infra_previous_receipt_file': str(prior)})
            tasks = [{'ansible.builtin.set_fact': variables}] + previous_tasks + [capture,
                {'ansible.builtin.set_fact': {'observed': '{{ ad_receipt_observation | ad_infra_receipt_normalize }}'}},
                {'ansible.builtin.assert': {'that': ["ad_receipt_previous.created_vms[0].uuid == '" + IDENTIFIER + "'",
                                                                  'observed.exists is sameas false']}}]
            play = [{'hosts': 'localhost', 'connection': 'local', 'gather_facts': False, 'tasks': tasks}]
            path = Path(directory) / 'fixture.yml'
            path.write_text(yaml.safe_dump(play, sort_keys=False))
            environment = dict(os.environ, ANSIBLE_FILTER_PLUGINS=str(ROOT / 'playbooks/filter_plugins'),
                               ANSIBLE_LOCAL_TEMP=directory, ANSIBLE_NOCOLOR='1')
            result = subprocess.run(['ansible-playbook', '-i', 'localhost,', str(path)],env=environment,
                                    capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_source_guards_precede_every_guest_mutation_and_finalization_follows_tls(self):
        plays = yaml.safe_load((ROOT / 'playbooks/aap-infra.yml').read_text())
        names = [play['name'] for play in plays]
        self.assertLess(names.index('Validate and persist AD provenance before any deployment effects'),
                        names.index('Create the domain controller VM on the hypervisor'))
        self.assertLess(names.index('Validate and persist AD provenance before any deployment effects'),
                        names.index('Prepare the domain controller'))
        self.assertLess(names.index('Verify LDAPS after all domain controller changes'),
                        names.index('Finalize the protected AD infrastructure receipt'))
        self.assertTrue(all(play.get('any_errors_fatal') is True and play.get('no_log') is True for play in plays))


if __name__ == '__main__':
    unittest.main()
