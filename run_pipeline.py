# run_pipeline.py
import sys
import os

# Add src to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))
sys.path.append(os.path.join(os.path.dirname(__file__), "pipelines"))

from pipelines.main_etl import run_etl_pipeline
from src.logger import logger


def main():
    """Main entry point for the ETL pipeline"""
    print("🚀 Automated ETL Pipeline")
    print("=" * 40)
    print("1. Run pipeline once")
    print("2. Schedule automated runs (every 2 minutes)")
    print("3. Exit")

    while True:
        choice = input("\nChoose option (1-3): ").strip()

        if choice == "1":
            # Run once immediately
            print("\n" + "=" * 50)
            success = run_etl_pipeline()
            if success:
                print("\n✅ Pipeline completed successfully!")
                print("📁 Check 'output_data/' for cleaned data")
                print("📝 Check 'logs/etl_log.txt' for details")
            else:
                print("\n❌ Pipeline completed with errors")
            break

        elif choice == "2":
            # Schedule for automation
            try:
                import schedule
                import time

                print("\n⏰ Scheduling pipeline to run every 2 minutes...")
                print("   Press Ctrl+C to stop the scheduler")

                # Schedule the job
                schedule.every(2).minutes.do(run_etl_pipeline)

                # Run once immediately
                print("\n" + "=" * 50)
                run_etl_pipeline()

                # Keep running scheduled jobs
                while True:
                    schedule.run_pending()
                    time.sleep(1)

            except KeyboardInterrupt:
                print("\n\n🛑 Scheduler stopped by user")
                break
            except ImportError:
                print("❌ Schedule library not installed. Run: pip install schedule")
                break

        elif choice == "3":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
