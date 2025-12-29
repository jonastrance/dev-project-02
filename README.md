# Market Research Scanner

Automated tool that scans various online sources weekly to identify trending business opportunities, startup ideas, and market trends.

## Features

- **Hacker News Scanner**: Monitors top tech/business stories
- **Product Hunt Integration**: Tracks trending new products
- **Reddit Business Communities**: Aggregates discussions from r/entrepreneur, r/startups, r/SideProject, r/sweatystartup
- **Automated Reports**: Generates markdown and JSON reports with ranked opportunities
- **Weekly Scheduling**: Can run automatically every week

## Data Sources

- Hacker News API (trending tech/business stories)
- Product Hunt (new product launches)
- Reddit business subreddits (community discussions)

## Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

## Usage

### Run a Single Scan (Immediate)

```bash
python market_scanner.py
```

Or use the scheduler with `--now` flag:

```bash
python scheduler.py --now
```

This will:
- Scan all configured sources
- Generate a report: `market_report_YYYY-MM-DD.md`
- Save raw data: `market_data_YYYY-MM-DD.json`

### Run Weekly (Scheduled)

```bash
python scheduler.py
```

This starts a daemon that runs every Monday at 9:00 AM.

### Using Cron (Alternative)

Add to your crontab for weekly Monday runs:

```bash
# Run every Monday at 9 AM
0 9 * * 1 cd /path/to/market_scanner && python3 market_scanner.py
```

## Output

### Markdown Report
Human-readable weekly report with:
- Summary statistics
- Top 20 opportunities ranked by engagement
- Categorized opportunities
- Direct links to sources

### JSON Data
Structured data for further analysis or integration with other tools.

## Configuration

Edit `market_scanner.py` to customize:

- **Keywords**: Modify keyword filters in each scanner method
- **Sources**: Add/remove subreddits or data sources
- **Limits**: Adjust number of items fetched (currently 25-30 per source)
- **Schedule**: Change timing in `scheduler.py`

## Rate Limiting & Ethics

This tool respects:
- API rate limits (delays between requests)
- robots.txt policies
- Uses public APIs and data where available
- Identifies itself with User-Agent headers

## Example Output

```markdown
# Weekly Market Research Report
Generated: 2025-12-29

## Top Opportunities
1. **New SaaS Tool Gets $50K MRR in 3 Months**
   - Source: Reddit r/entrepreneur
   - Category: Community Discussion
   - Score: 1,234
```

## Future Enhancements

- Google Trends integration
- Twitter/X trending business topics
- Email notifications
- Web dashboard
- Sentiment analysis
- Market size estimation

## License

MIT
