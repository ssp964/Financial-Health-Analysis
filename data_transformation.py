import pandas as pd
import numpy as np


class DataTransformation:
    def __init__(self, data):
        self.__data = data

    def check_missing_values(self):
        return self.__data.isnull().sum()

    def display_data(self):
        return self.__data.head(5)
