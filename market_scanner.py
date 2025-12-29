#!/usr/bin/env python3
"""
Market Research Scanner - Weekly Business Opportunity Finder
Scans various online sources for trending business ideas and opportunities
"""

import requests
from bs4 import BeautifulSoup
from datetime import datetime
from typing import List, Dict
import json
import time


class MarketScanner:
    def __init__(self):
        self.opportunities = []
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

    def scan_hacker_news(self) -> List[Dict]:
        """Scrape top stories from Hacker News for tech/business trends"""
        print("Scanning Hacker News...")
        opportunities = []

        try:
            # Get top stories from HN API
            response = requests.get('https://hacker-news.firebaseio.com/v0/topstories.json')
            story_ids = response.json()[:30]  # Top 30 stories

            for story_id in story_ids:
                story_url = f'https://hacker-news.firebaseio.com/v0/item/{story_id}.json'
                story_data = requests.get(story_url).json()

                if story_data and 'title' in story_data:
                    # Filter for business-related keywords
                    title = story_data.get('title', '').lower()
                    keywords = ['startup', 'revenue', 'saas', 'business', 'making',
                               'launch', 'market', 'profit', 'monetize', 'indie']

                    if any(keyword in title for keyword in keywords):
                        opportunities.append({
                            'source': 'Hacker News',
                            'title': story_data.get('title'),
                            'url': story_data.get('url', f"https://news.ycombinator.com/item?id={story_id}"),
                            'score': story_data.get('score', 0),
                            'category': 'Tech/Startup'
                        })

                time.sleep(0.1)  # Rate limiting

        except Exception as e:
            print(f"Error scanning Hacker News: {e}")

        return opportunities

    def scan_product_hunt(self) -> List[Dict]:
        """Scrape Product Hunt for trending new products"""
        print("Scanning Product Hunt...")
        opportunities = []

        try:
            url = 'https://www.producthunt.com/'
            response = requests.get(url, headers=self.headers)
            soup = BeautifulSoup(response.content, 'html.parser')

            # Note: Product Hunt's structure may change; this is a basic scraper
            # A more robust solution would use their official API
            opportunities.append({
                'source': 'Product Hunt',
                'title': 'Check trending products manually',
                'url': 'https://www.producthunt.com/',
                'score': 0,
                'category': 'New Products',
                'note': 'Consider using Product Hunt API for detailed data'
            })

        except Exception as e:
            print(f"Error scanning Product Hunt: {e}")

        return opportunities

    def scan_reddit_business(self) -> List[Dict]:
        """Scrape business-related subreddits for opportunities"""
        print("Scanning Reddit business communities...")
        opportunities = []

        subreddits = ['entrepreneur', 'startups', 'SideProject', 'sweatystartup']

        try:
            for subreddit in subreddits:
                url = f'https://www.reddit.com/r/{subreddit}/hot.json?limit=25'
                response = requests.get(url, headers={**self.headers, 'User-Agent': 'MarketScanner/1.0'})

                if response.status_code == 200:
                    data = response.json()
                    posts = data.get('data', {}).get('children', [])

                    for post in posts:
                        post_data = post.get('data', {})
                        title = post_data.get('title', '')

                        # Filter for opportunity-related posts
                        keywords = ['idea', 'made $', 'revenue', 'launched', 'selling',
                                   'profitable', 'business', 'opportunity', 'niche']

                        if any(keyword in title.lower() for keyword in keywords):
                            opportunities.append({
                                'source': f'Reddit r/{subreddit}',
                                'title': title,
                                'url': f"https://reddit.com{post_data.get('permalink', '')}",
                                'score': post_data.get('score', 0),
                                'category': 'Community Discussion'
                            })

                time.sleep(2)  # Reddit rate limiting

        except Exception as e:
            print(f"Error scanning Reddit: {e}")

        return opportunities

    def analyze_trends(self) -> Dict:
        """Analyze collected opportunities and rank them"""
        print("Analyzing opportunities...")

        # Sort by score/popularity
        sorted_opps = sorted(self.opportunities, key=lambda x: x.get('score', 0), reverse=True)

        # Categorize by type
        categories = {}
        for opp in sorted_opps:
            cat = opp.get('category', 'Other')
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(opp)

        return {
            'total_opportunities': len(self.opportunities),
            'top_opportunities': sorted_opps[:20],
            'by_category': categories,
            'scan_date': datetime.now().isoformat()
        }

    def generate_report(self, analysis: Dict) -> str:
        """Generate a formatted markdown report"""
        report = f"""# Weekly Market Research Report
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Summary
- Total opportunities found: {analysis['total_opportunities']}
- Categories: {len(analysis['by_category'])}

## Top 20 Opportunities (by popularity/score)

"""

        for i, opp in enumerate(analysis['top_opportunities'], 1):
            report += f"""### {i}. {opp['title']}
- **Source:** {opp['source']}
- **Category:** {opp['category']}
- **Score/Engagement:** {opp['score']}
- **Link:** {opp['url']}

"""

        report += "\n## By Category\n\n"

        for category, opps in analysis['by_category'].items():
            report += f"### {category} ({len(opps)} opportunities)\n"
            for opp in opps[:5]:  # Top 5 per category
                report += f"- [{opp['title']}]({opp['url']}) (Score: {opp['score']})\n"
            report += "\n"

        return report

    def run_scan(self):
        """Execute full scan of all sources"""
        print("Starting market research scan...\n")

        # Collect from all sources
        self.opportunities.extend(self.scan_hacker_news())
        self.opportunities.extend(self.scan_product_hunt())
        self.opportunities.extend(self.scan_reddit_business())

        # Analyze and generate report
        analysis = self.analyze_trends()
        report = self.generate_report(analysis)

        # Save report
        timestamp = datetime.now().strftime('%Y-%m-%d')
        filename = f'market_report_{timestamp}.md'

        with open(filename, 'w') as f:
            f.write(report)

        # Also save JSON data
        json_filename = f'market_data_{timestamp}.json'
        with open(json_filename, 'w') as f:
            json.dump(analysis, f, indent=2)

        print(f"\nScan complete!")
        print(f"Report saved to: {filename}")
        print(f"Data saved to: {json_filename}")

        return report


if __name__ == '__main__':
    scanner = MarketScanner()
    scanner.run_scan()
