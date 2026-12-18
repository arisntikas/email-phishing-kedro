"""
This is a boilerplate pipeline 'model_training'
generated using Kedro 1.9.0
"""
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier
def train_logistic_regression(X_train, y_train):
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train['label'].values)
    return model
def train_gradient_boosting(X_train, y_train):
    gb = GradientBoostingClassifier(random_state=0).fit(X_train, y_train['label'].values)
    return gb