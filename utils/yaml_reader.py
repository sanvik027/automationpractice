import yaml
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

def read_yaml(folder,filename):
    yaml_path = ROOT_DIR / folder/filename
    with open(yaml_path, 'r') as file:
        return yaml.safe_load(file)

