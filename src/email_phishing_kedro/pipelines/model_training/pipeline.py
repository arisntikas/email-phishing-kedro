"""
This is a boilerplate pipeline 'model_training'
generated using Kedro 1.9.0
"""
from kedro.pipeline import Node, Pipeline
from .nodes import train_logistic_regression, train_gradient_boosting
def create_pipeline(**kwargs) -> Pipeline:
    return Pipeline([
        Node(func=train_logistic_regression,inputs=["X_train", "y_train"],outputs="logistic_model",name="train_logistic_regression_node"),
        Node(func=train_gradient_boosting,inputs=["X_train", "y_train"],outputs="gradient_boosting_model",name="train_gradient_boosting_node")])