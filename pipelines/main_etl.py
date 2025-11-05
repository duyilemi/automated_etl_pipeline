# pipelines/main_etl.py
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data
from src.logger import logger


class ETLPipeline:
    def __init__(self):
        self.name = "Main ETL Pipeline"

    def run(self):
        """Execute the complete ETL process"""
        logger.log(f"=== STARTING {self.name} ===")

        try:
            # Step 1: Extract
            logger.log("PHASE 1: EXTRACTION")
            raw_data = extract_data()

            if raw_data.empty:
                logger.log("Pipeline stopped: No data extracted")
                return False

            # Step 2: Transform
            logger.log("PHASE 2: TRANSFORMATION")
            cleaned_data = transform_data(raw_data)

            if cleaned_data.empty:
                logger.log("Pipeline stopped: No data after transformation")
                return False

            # Step 3: Load
            logger.log("PHASE 3: LOADING")
            success = load_data(cleaned_data)

            if success:
                logger.log(f"=== {self.name} COMPLETED SUCCESSFULLY ===")
            else:
                logger.log(f"=== {self.name} COMPLETED WITH ERRORS ===")

            return success

        except Exception as e:
            logger.log(f"Pipeline failed with error: {str(e)}", "ERROR")
            return False


# Convenience function
def run_etl_pipeline():
    pipeline = ETLPipeline()
    return pipeline.run()
