from dependency_crawler import DependencyCrawler
from split_calculator import SplitCalculator
from reward_forwarder import RewardForwarder
from config import SplitWaveConfig
from typing import Dict

class UpstreamSplitWave:
    def __init__(self, config_path: str = "split_wave_config.json"):
        self.config = SplitWaveConfig(config_path)
        self.crawler = DependencyCrawler()
        self.calculator = SplitCalculator(self.config.get_split_percent())
        self.forwarder = RewardForwarder(self.config.get_drips_api_url())
    
    def process_reward(self, contributor_id: str, reward_amount: str, 
                      project_path: str = ".") -> Dict:
        """Process reward with upstream dependency splits"""
        
        # 1. Scan dependencies
        all_deps = self.crawler.scan_dependencies(project_path)
        
        # 2. Filter excluded dependencies
        filtered_deps = {dep for dep in all_deps if not self.config.is_excluded(dep)}
        
        # 3. Calculate splits
        splits = self.calculator.calculate_splits(
            reward_amount=reward_amount,
            dependencies=filtered_deps,
            custom_splits=self.config.get_custom_splits()
        )
        
        # 4. Forward splits to upstream dependencies
        forward_result = self.forwarder.forward_splits(contributor_id, splits)
        
        # 5. Calculate contributor's remaining amount
        contributor_amount = self.calculator.get_contributor_amount(reward_amount, splits)
        
        return {
            "contributor_id": contributor_id,
            "original_reward": reward_amount,
            "contributor_amount": contributor_amount,
            "dependencies_found": len(all_deps),
            "dependencies_rewarded": len(filtered_deps),
            "splits": splits,
            "forward_results": forward_result
        }

def main():
    """Example usage"""
    wave = UpstreamSplitWave()
    
    result = wave.process_reward(
        contributor_id="0xUser123...",
        reward_amount="1000 USDC",
        project_path="."
    )
    
    print(f"Processed reward for {result['contributor_id']}")
    print(f"Original: {result['original_reward']}")
    print(f"Contributor gets: {result['contributor_amount']}")
    print(f"Dependencies rewarded: {result['dependencies_rewarded']}")

if __name__ == "__main__":
    main()