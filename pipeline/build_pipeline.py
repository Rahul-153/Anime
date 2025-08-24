from src.data_loader import AnimeDataLoader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exception import CustomException

load_dotenv()

logger = get_logger(__name__)

def main():
    try:
        logger.info("Building the data pipeline")

        loader = AnimeDataLoader(original_csv="data/anime_with_synopsis.csv", updated_csv="data/updated_csv.csv")
        processed_csv = loader.load_and_process()

        logger.info("Data loaded and processed successfully...")

        vector_builder = VectorStoreBuilder(csv_path=processed_csv)

        vector_builder.create_vector_store()

        logger.info("Vector store created successfully...")
    except Exception as e:
        logger.error(f"Error in building the pipeline: {str(e)}")
        raise CustomException("Error in building the pipeline", e)
    
if __name__ == "__main__":
    main()