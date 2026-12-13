"""Pure deployment provenance checks; native Ansible owns every effect.

CoP manages AAP objects, but does not model creation ownership of guest files
and DHCP rows. This small validator makes no API, filesystem or subprocess calls.
See ../../README.md#deployment-only-infrastructure-receipts--first-draft.
"""

import copy
import uuid
import xml.etree.ElementTree as ET

from ansible.errors import AnsibleFilterError


def require(condition, message):
    if not condition:
        raise AnsibleFilterError(message)


def canonical(node):
    return [node.tag, [list(item) for item in sorted(node.attrib.items())],
            (node.text or '').strip(), [canonical(child) for child in node]]


def domain(xml):
    root = ET.fromstring(xml)
    disks, nics = [], []
    for node in root.findall("./devices/disk[@device='disk']"):
        source = node.find('source')
        require(source is not None and source.get('file'), 'Only file-backed DC disks can be recorded')
        disks.append(source.get('file'))
    for node in root.findall('./devices/interface'):
        source, mac = node.find('source'), node.find('mac')
        require(source is not None and source.get('network') and mac is not None,
                'Only declared libvirt-network DC interfaces can be recorded')
        nics.append({'network': source.get('network'), 'mac': mac.get('address', '').lower()})
    require(root.find('./os/varstore') is None, 'Unrecorded UEFI varstore storage requires reconciliation')
    nvram = root.find('./os/nvram')
    path = ''
    if nvram is not None:
        require(nvram.get('type', 'file') == 'file', 'Only file-backed DC NVRAM can be recorded')
        source = nvram.find('source')
        path = (nvram.text or '').strip() or (source.get('file', '') if source is not None else '')
        require(bool(path), 'DC NVRAM has no exact file identity')
    identifier = str(uuid.UUID(root.findtext('uuid')))
    require(identifier != '00000000-0000-0000-0000-000000000000', 'A nonzero native domain UUID is required')
    return {'name': root.findtext('name'), 'uuid': identifier,
            'disks': sorted(disks), 'nics': sorted(nics, key=lambda item: (item['network'], item['mac'])),
            'nvram': path}


def network(xml):
    root = ET.fromstring(xml)
    hosts = []
    for dhcp in root.findall('./ip/dhcp'):
        for host in list(dhcp.findall('host')):
            hosts.append([list(item) for item in sorted(host.attrib.items())])
            dhcp.remove(host)
    return {'structure': canonical(root), 'hosts': sorted(hosts)}


def normalize(observation):
    result = copy.deepcopy(observation)
    capabilities = ET.fromstring(result.pop('capabilities_xml'))
    require(capabilities.tag == 'capabilities' and capabilities.findtext('./host/uuid'),
            'Actual libvirt capabilities host UUID evidence is required')
    result['provider_uuid'] = str(uuid.UUID(capabilities.findtext('./host/uuid')))
    require(result['provider_uuid'] != '00000000-0000-0000-0000-000000000000', 'A nonzero native provider UUID is required')
    current = result.pop('domain_xml')
    configured = result.pop('domain_config_xml')
    result['domain'] = domain(current) if result['exists'] else None
    persistent = domain(configured) if result['exists'] else None
    require(result['domain'] == persistent, 'Current and persistent DC identities differ')
    result['network'] = network(result.pop('network_xml'))
    result['network_config'] = network(result.pop('network_config_xml'))
    return result


def expected(definition):
    return {'name': definition['name'], 'os': 'windows', 'ip': definition['ip'],
            'disks': [definition['disk']], 'nics': [{'network': definition['network'],
            'mac': definition['mac'].lower(), 'ip': definition['ip']}],
            'nvram': definition['nvram'] if definition.get('uefi') else ''}


def match_observation(observation, definition, identifier=None):
    desired, guest = expected(definition), observation['domain']
    require(guest is not None and guest['name'] == desired['name'], 'The expected DC domain is missing')
    require(identifier is None or guest['uuid'] == identifier, 'The recorded DC has a replacement UUID')
    require(guest['disks'] == desired['disks'], 'The DC disk set differs from its creation identity')
    require(guest['nvram'] == desired['nvram'], 'The DC NVRAM path differs from its creation identity')
    require(guest['nics'] == [{key: value for key, value in item.items() if key != 'ip'} for item in desired['nics']],
            'The DC NIC set differs from its creation identity')
    for key in ['disk_stat'] + (['nvram_stat'] if desired['nvram'] else []):
        state = observation[key]
        require(state.get('exists') is True and state.get('isreg') is True and not state.get('islnk'),
                'A recorded DC file is missing, replaced by a link, or not regular')
    for key in ['network', 'network_config']:
        candidates = [dict(row) for row in observation[key]['hosts']
                      if dict(row).get('mac', '').lower() == definition['mac'].lower()
                      or dict(row).get('ip') == definition['ip']]
        require(len(candidates) == 1 and candidates[0].get('mac', '').lower() == definition['mac'].lower()
                and candidates[0].get('ip') == definition['ip'], 'The DC DHCP MAC/IP identity differs')
    return True


def start(previous, before, definition, target):
    if previous:
        require(previous.get('provider_uuid') == before['provider_uuid'], 'AD provider differs from its prior receipt')
        require(all(item.get('provider_uuid') == before['provider_uuid'] for item in previous.get('created_vms', [])),
                'AD creation provenance lacks the current provider identity')
        require(previous.get('complete') is True and previous.get('effects_complete') is True,
                'A partial AD infrastructure receipt requires explicit reconciliation')
        require(previous.get('instance_key', target) == target
                and previous.get('project_label', 'windows_ad') == 'windows_ad', 'The prior AD receipt belongs to another instance/use case')
        records = previous.get('created_vms', [])
        require(len(records) == 1 and records[0].get('created_by_deploy_usecase') is True,
                'A complete exact DC creation receipt is required for a repeat')
        old, desired = records[0], expected(definition)
        require(all(old.get(key, '') == value for key, value in desired.items()),
                'The current DC configuration differs from its creation receipt')
        match_observation(before, definition, old['uuid'])
    elif before['exists']:
        require(False, 'An unknown pre-existing domain controller must not be modified in tracked mode')
    else:
        require(before['disk_stat'].get('exists') is False, 'An orphan DC disk must be reconciled before creation')
        if definition.get('uefi'):
            require(before['nvram_stat'].get('exists') is False, 'A pre-existing DC NVRAM file must be reconciled before creation')
        for key in ['network', 'network_config']:
            require(not any(dict(row).get('mac', '').lower() == definition['mac'].lower()
                            or dict(row).get('ip') == definition['ip'] for row in before[key]['hosts']),
                    'A pre-existing DHCP MAC/IP reservation must be reconciled before creation')
    references = []
    if before['exists']:
        references = [{key: copy.deepcopy(value) for key, value in previous['created_vms'][0].items()
                       if key != 'inventory_hosts'}]
    return {'schema_version': 1, 'complete': False, 'effects_complete': False,
            'provider_uuid': before['provider_uuid'], 'referenced_vms': references,
            'created_vms': copy.deepcopy(previous.get('created_vms', [])),
            'deployment_baseline': copy.deepcopy(previous.get('deployment_baseline', before)),
            'external_effects': [], 'hooks': {}}


def finish(previous, before, applied, definition, created, target, verified=False):
    result = start(previous, before, definition, target)
    require(applied['provider_uuid'] == before['provider_uuid'], 'AD provider changed during deployment')
    require(set(created) == (set() if before['exists'] else {definition['name']}),
            'Actual shared-role creation results do not match the baseline')
    old_uuid = previous['created_vms'][0]['uuid'] if previous else None
    match_observation(applied, definition, old_uuid)
    for key in ['network', 'network_config']:
        require(before[key]['structure'] == applied[key]['structure'], 'The shared network definition changed during DC deployment')
        require(all(row in applied[key]['hosts'] for row in before[key]['hosts']),
                'A pre-existing DHCP reservation changed during DC deployment')
    record = expected(definition)
    if not record['nvram']:
        del record['nvram']
    record.update({'created_by_deploy_usecase': True, 'provider_uuid': applied['provider_uuid'],
                   'uuid': applied['domain']['uuid'], 'inventory_hosts': []})
    reference = {key: copy.deepcopy(value) for key, value in record.items() if key != 'inventory_hosts'}
    result.update({'referenced_vms': [reference], 'created_vms': [record], 'complete': verified is True, 'effects_complete': verified is True})
    return result


class FilterModule:
    def filters(self):
        return {'ad_infra_receipt_normalize': normalize, 'ad_infra_receipt_start': start,
                'ad_infra_receipt_finish': finish}
