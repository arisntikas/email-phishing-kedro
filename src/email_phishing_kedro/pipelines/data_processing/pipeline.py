from kedro.pipeline import Pipeline, node, pipeline
from .nodes import clean_data, split_data


def create_pipeline(**kwargs) -> Pipeline:
    return pipeline(
        [
            node(
                func=clean_data,
                inputs="raw_phishing_data",
                outputs="cleaned_phishing_data",
                name="clean_data_node",
            ),
            node(
                func=split_data,
                inputs="cleaned_phishing_data",
                outputs=["X_train", "X_test", "y_train", "y_test"],
                name="split_data_node",
            ),
        ]
    )
