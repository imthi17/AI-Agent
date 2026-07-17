import plotly.express as px


class ChartService:

    def create_bar_chart(self, df, column):
        fig = px.bar(
            df[column].value_counts().reset_index(),
            x="index",
            y=column,
            title=f"{column} Distribution"
        )
        return fig.to_json()

    def create_histogram(self, df, column):
        fig = px.histogram(
            df,
            x=column,
            title=f"{column} Histogram"
        )
        return fig.to_json()


chart_service = ChartService()