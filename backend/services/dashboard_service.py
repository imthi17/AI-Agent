import pandas as pd


class DashboardService:
    def generate_dashboard(self, df: pd.DataFrame):
        """Generate dashboard statistics from a dataframe."""

        numeric_columns = df.select_dtypes(include="number").columns.tolist()
        categorical_columns = df.select_dtypes(include="object").columns.tolist()

        dashboard = {
            "kpis": {
                "rows": len(df),
                "columns": len(df.columns),
                "numeric_columns": len(numeric_columns),
                "categorical_columns": len(categorical_columns),
                "missing_values": int(df.isnull().sum().sum())
            },
            "numeric_columns": numeric_columns,
            "categorical_columns": categorical_columns,
            "preview": df.head(10).to_dict(orient="records")
        }

        return dashboard


dashboard_service = DashboardService()