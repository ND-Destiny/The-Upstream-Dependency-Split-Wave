import json
import re
import os
from typing import Dict, List, Set

class DependencyCrawler:
    def scan_dependencies(self, project_path: str) -> Set[str]:
        """Scan project for upstream dependencies from package.json and go.mod"""
        dependencies = set()
        
        # Scan package.json
        package_json_path = os.path.join(project_path, "package.json")
        if os.path.exists(package_json_path):
            dependencies.update(self._scan_package_json(package_json_path))
        
        # Scan go.mod
        go_mod_path = os.path.join(project_path, "go.mod")
        if os.path.exists(go_mod_path):
            dependencies.update(self._scan_go_mod(go_mod_path))
        
        return dependencies
    
    def _scan_package_json(self, file_path: str) -> Set[str]:
        """Extract dependencies from package.json"""
        with open(file_path, 'r') as f:
            data = json.load(f)
        
        deps = set()
        for dep_type in ['dependencies', 'devDependencies']:
            if dep_type in data:
                deps.update(data[dep_type].keys())
        
        return deps
    
    def _scan_go_mod(self, file_path: str) -> Set[str]:
        """Extract dependencies from go.mod"""
        deps = set()
        with open(file_path, 'r') as f:
            content = f.read()
        
        # Match require blocks and individual requires
        require_pattern = r'require\s+([^\s]+)'
        matches = re.findall(require_pattern, content)
        
        for match in matches:
            if match != '(':
                deps.add(match.strip())
        
        return deps