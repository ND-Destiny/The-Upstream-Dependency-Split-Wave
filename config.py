import json
import os
from typing import Dict, Optional

class SplitWaveConfig:
    def __init__(self, config_path: str = "split_wave_config.json"):
        self.config_path = config_path
        self.config = self._load_config()
    
    def _load_config(self) -> Dict:
        """Load configuration from file or create default"""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                return json.load(f)
        
        return self._default_config()
    
    def _default_config(self) -> Dict:
        """Default configuration"""
        return {
            "default_split_percent": 10.0,
            "drips_api_url": "https://api.drips.network",
            "custom_splits": {},
            "excluded_dependencies": ["@types/*", "typescript", "eslint*"]
        }
    
    def save_config(self):
        """Save current configuration to file"""
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get_split_percent(self) -> float:
        return self.config.get("default_split_percent", 10.0)
    
    def get_custom_splits(self) -> Dict[str, float]:
        return self.config.get("custom_splits", {})
    
    def get_drips_api_url(self) -> str:
        return self.config.get("drips_api_url", "https://api.drips.network")
    
    def is_excluded(self, dependency: str) -> bool:
        """Check if dependency should be excluded from splits"""
        excluded = self.config.get("excluded_dependencies", [])
        for pattern in excluded:
            if pattern.endswith("*"):
                if dependency.startswith(pattern[:-1]):
                    return True
            elif dependency == pattern:
                return True
        return False