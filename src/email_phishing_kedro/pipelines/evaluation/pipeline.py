from kedro.pipeline import Node, Pipeline
from .nodes import evaluate_model, predict_emails
def create_pipeline(**kwargs) -> Pipeline:
    return Pipeline([
        Node(func=evaluate_model,inputs=["logistic_model", "X_test", "y_test"],outputs="logistic_auc",name="evaluate_logistic_regression_node"),
        Node(func=evaluate_model,inputs=["gradient_boosting_model", "X_test", "y_test"],outputs="gradient_boosting_auc",name="evaluate_gradient_boosting_node"),
        Node(func=predict_emails,inputs=["gradient_boosting_model", "X_test"],outputs="email_predictions",name="predict_emails_node")
    ])