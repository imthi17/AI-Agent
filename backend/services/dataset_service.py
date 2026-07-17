import pandas as pd


class DatasetService:

    def __init__(self):
        self.df = None

    def load_file(self, file_path):

        if file_path.endswith(".csv"):
            self.df = pd.read_csv(file_path)

        elif file_path.endswith(".xlsx"):
            self.df = pd.read_excel(file_path)

        else:
            raise Exception("Unsupported File")

        return self.df

    def get_dataframe(self):
        return self.df

    def profile(self):

        if self.df is None:
            return None

        profile = {
            "rows": len(self.df),
            "columns": len(self.df.columns),
            "column_names": self.df.columns.tolist(),
            "data_types": self.df.dtypes.astype(str).to_dict(),
            "missing_values": self.df.isnull().sum().to_dict()
        }

        return profile


dataset_service = DatasetService()