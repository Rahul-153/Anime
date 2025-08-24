from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY,MODEL_NAME
from utils.logger import get_logger
from utils.custom_exception import CustomException

logger = get_logger(__name__)

class AnimeRecommendationPipeline:
    def __init__(self,persist_dir: str = "chroma_db"):
        try:
            logger.info("Initializinng Reccomendation Pipeline")

            vector_builder = VectorStoreBuilder(csv_path="",persist_dir=persist_dir)

            retriever = vector_builder.load_vector_store().as_retriever()

            self.recommender = AnimeRecommender(retriever=retriever,api_key=GROQ_API_KEY,model_name=MODEL_NAME)

            logger.info("Pipeline Initialized Successfully")
        except Exception as e:
            logger.error(f"Error initializing pipeline {str(e )}")
            raise CustomException("Error initializing pipeline",e)
    
    def recommend(self,question:str):
        try:
            logger.info(f"Received a query {question}")
            recommendations = self.recommender.get_recommendations(question)
            logger.info("Recommendations Generated Successfully")
            return recommendations
        except Exception as e:
            logger.error(f"Error generating recommendations: {str(e)}")
            raise CustomException("Error generating recommendations",e)

