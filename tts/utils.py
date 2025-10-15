import torch
import yaml


def load_config(config_file="config.yaml"):
    """Load configuration from YAML file."""
    with open(config_file, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def get_device(device_config):
    """Determine device based on configuration."""
    if device_config == "auto":
        return "cuda:0" if torch.cuda.is_available() else "cpu"
    return device_config


def save_config(config, config_file="config.yaml"):
    """Save configuration to YAML file."""
    with open(config_file, 'w', encoding='utf-8') as f:
        yaml.dump(config, f, default_flow_style=False, allow_unicode=True)


def update_config(config, updates):
    """Update configuration with new values."""
    for key, value in updates.items():
        if isinstance(value, dict) and key in config:
            config[key].update(value)
        else:
            config[key] = value
    return config
