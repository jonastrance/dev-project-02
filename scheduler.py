#!/usr/bin/env python3
"""
Scheduler for running weekly market scans
Can be run as a cron job or continuously
"""

import schedule
import time
from market_scanner import MarketScanner


def run_weekly_scan():
    """Execute the weekly market scan"""
    print(f"\n{'='*60}")
    print("Running scheduled weekly market scan...")
    print(f"{'='*60}\n")

    scanner = MarketScanner()
    scanner.run_scan()


def run_scheduler_daemon():
    """Run as a continuous daemon that executes weekly"""
    # Schedule for every Monday at 9 AM
    schedule.every().monday.at("09:00").do(run_weekly_scan)

    print("Market Scanner Scheduler Started")
    print("Will run every Monday at 9:00 AM")
    print("Press Ctrl+C to stop\n")

    # Run once immediately on startup
    run_weekly_scan()

    # Then wait for scheduled runs
    while True:
        schedule.run_pending()
        time.sleep(3600)  # Check every hour


if __name__ == '__main__':
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == '--now':
        # Run immediately once
        run_weekly_scan()
    else:
        # Run as daemon
        try:
            run_scheduler_daemon()
        except KeyboardInterrupt:
            print("\nScheduler stopped.")
