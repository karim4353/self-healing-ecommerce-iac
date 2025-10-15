import requests, time, argparse, yaml, random
parser = argparse.ArgumentParser()
parser.add_argument('--scenario', default='load/scenarios/normal.yaml')
parser.add_argument('--target', default='http://localhost:8080/items')
args = parser.parse_args()
with open(args.scenario) as f:
    sc = yaml.safe_load(f)
for i in range(sc.get('requests', 50)):
    try:
        r = requests.get(args.target, timeout=2)
        print(i, r.status_code)
    except Exception as e:
        print('err', e)
    time.sleep(sc.get('interval', 0.1))
