import pandas as pd
import numpy as np


class DataIngestion:
    def __init__(self, data_path):
        self.data_path = data_path
        self.__data = None

    def load_data(self):
        """
        This function loads the data from the csv file and prints the first 5 rows.
        """
        try:
            self.__data = pd.read_csv(self.data_path, parse_dates=["Date"])
            print("File loaded successfully!")
            print("DataFrame shape:", self.__data.shape)
            return self.__data
        except Exception as e:
            print(f"Error loading data: {e}")
            self.__data = None
