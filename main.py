import json

def load_config():
    with open('config.json', 'r') as f:
        config = json.load(f)
    return config

def main():
    config = load_config()
    print(f"App Name: {config['app name']}")
    print(f"Version: {config['version']}")

if __name__ == "__main__":
    main()