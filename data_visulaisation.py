import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd


class DataVisualisation:
    def __init__(self, data):
        self.__data = data

    def get_available_columns(self):
        """
        Returns a list of all available column names in the dataset.
        """
        return list(self.__data.columns)

    def get_data_info(self):
        """
        Returns basic information about the dataset including shape and column names.
        """
        return {
            "shape": self.__data.shape,
            "columns": list(self.__data.columns),
            "data_types": dict(self.__data.dtypes),
            "sample_data": self.__data.head(3).to_dict(),
        }

    def plot_boxplot(self, columns_to_plot, title=None):
        plt.figure(figsize=(14, 7))
        sns.boxplot(data=self.__data[columns_to_plot], orient="h", showfliers=True)
        plt.title(title if title else "Boxplots of Key Metrics")
        plt.show()

    def plot_line_chart(
        self, columns_to_plot=None, x=None, y=None, custom_data=None, title=None
    ):
        """
        Returns a line plot of the data
        """

        plt.figure(figsize=(14, 7))

        # Normalize y to always be a list
        if y is None:
            raise ValueError("y parameter is required")

        y_cols = [y] if isinstance(y, str) else list(y)

        # Option 1: Use columns_to_plot with self.__data
        if columns_to_plot is not None and custom_data is None:
            if x is None:
                raise ValueError(
                    "When using columns_to_plot, x column name must be specified"
                )

            # Validate columns exist in the instance data
            all_cols = [x] + y_cols
            missing_cols = [col for col in all_cols if col not in self.__data.columns]
            if missing_cols:
                raise ValueError(f"Columns not found in dataset: {missing_cols}")

            # Select only the required columns
            plot_data = self.__data[all_cols].copy()

        # Option 2: Use a custom DataFrame
        elif custom_data is not None and columns_to_plot is None:
            if not isinstance(custom_data, pd.DataFrame):
                raise ValueError("custom_data parameter must be a pandas DataFrame")

            if x is None:
                raise ValueError(
                    "When using custom_data parameter, x column name must be specified"
                )

            # Validate columns exist in the provided data
            all_cols = [x] + y_cols
            missing_cols = [col for col in all_cols if col not in custom_data.columns]
            if missing_cols:
                raise ValueError(f"Columns not found in custom_data: {missing_cols}")

            # Select only the required columns
            plot_data = custom_data[all_cols].copy()

        else:
            raise ValueError(
                "Must specify either 'columns_to_plot' OR 'custom_data', not both or neither"
            )

        # If multiple y columns → melt for seaborn
        if len(y_cols) > 1:
            melted_data = plot_data.melt(
                id_vars=[x], value_vars=y_cols, var_name="Series", value_name="Value"
            )
            sns.lineplot(data=melted_data, x=x, y="Value", hue="Series", marker="o")
        else:
            sns.lineplot(data=plot_data, x=x, y=y_cols[0], marker="o")

        plt.title(title if title else "Line Plot")
        plt.tight_layout()
        plt.show()
