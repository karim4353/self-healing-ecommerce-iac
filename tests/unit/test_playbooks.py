import yaml
def test_playbook_parsing():
    with open('self_healer/playbooks/sample_playbook.yaml') as f:
        data = yaml.safe_load(f)
    assert data['alert'] == 'APILatencyHigh'
