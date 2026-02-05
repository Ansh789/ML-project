import os #os helps you interact with the operating system.
import sys #Used heavily in custom exception handling.
from src.exception import CustomException
from src.logger import logging #When your pipeline fails in production, 
#logs tell you exactly where and why.
import pandas as pd

from sklearn.model_selection import train_test_split
from dataclasses import dataclass

@dataclass
class DataIngestionConfig:
    train_data_path: str=os.path.join('artifacts','train.csv')
    test_data_path: str=os.path.join('artifacts','test.csv')
    raw_data_path: str=os.path.join('artifacts','data.csv')

class DataIngestion:
    def __init__(self):
        self.ingestion_config = DataIngestionConfig()

    def initiate_data_ingestion(self): 
        logging.info("enter the data ingestion method or component")
        try:
            # use raw string for Windows path to avoid escape issues
            csv_path = r"C:\Users\anshv\OneDrive\Desktop\practice folder ml\8-new learning of krish naik.ipynb\22.project advance house predection\mlproject-main+(2)\mlproject-main\notebook\data\student score csv\stud.csv"
            df = pd.read_csv(csv_path)
            logging.info('Read the dataset as dataframe')

            # create artifacts directory if not exists
            os.makedirs(os.path.dirname(self.ingestion_config.raw_data_path), exist_ok=True)

            # save raw data
            df.to_csv(self.ingestion_config.raw_data_path, index=False)
            logging.info(f"Saved raw data to: {self.ingestion_config.raw_data_path}")

            # train test split
            train_set, test_set = train_test_split(df, test_size=0.2, random_state=42)

            train_set.to_csv(self.ingestion_config.train_data_path, index=False)
            test_set.to_csv(self.ingestion_config.test_data_path, index=False)
            logging.info(f"Saved train data to: {self.ingestion_config.train_data_path}")
            logging.info(f"Saved test data to: {self.ingestion_config.test_data_path}")

            return (
                self.ingestion_config.train_data_path,
                self.ingestion_config.test_data_path,
            )
        except Exception as e:
            logging.exception('Error in data ingestion')
            raise CustomException(e, sys)
        
if __name__ == "__main__":
    obj = DataIngestion()
    paths = obj.initiate_data_ingestion()
    print(f"Train/Test files created:\n{paths[0]}\n{paths[1]}")
