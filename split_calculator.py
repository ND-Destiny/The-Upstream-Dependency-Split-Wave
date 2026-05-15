from typing import Dict, List, Set
from decimal import Decimal

class SplitCalculator:
    def __init__(self, default_split_percent: float = 10.0):
        self.default_split_percent = default_split_percent
    
    def calculate_splits(self, reward_amount: str, dependencies: Set[str], 
                        custom_splits: Dict[str, float] = None) -> List[Dict]:
        """Calculate reward splits for upstream dependencies"""
        amount = Decimal(reward_amount.replace(' USDC', ''))
        splits = []
        
        if not dependencies:
            return splits
        
        # Calculate per-dependency split
        total_split_percent = self.default_split_percent
        per_dep_percent = total_split_percent / len(dependencies)
        
        for dep in dependencies:
            split_percent = custom_splits.get(dep, per_dep_percent) if custom_splits else per_dep_percent
            split_amount = amount * Decimal(split_percent / 100)
            
            splits.append({
                "target": dep,
                "percent": f"{split_percent}%",
                "amount": f"{split_amount} USDC"
            })
        
        return splits
    
    def get_contributor_amount(self, reward_amount: str, splits: List[Dict]) -> str:
        """Calculate remaining amount for contributor after splits"""
        amount = Decimal(reward_amount.replace(' USDC', ''))
        
        total_split = sum(Decimal(split["amount"].replace(' USDC', '')) for split in splits)
        contributor_amount = amount - total_split
        
        return f"{contributor_amount} USDC"