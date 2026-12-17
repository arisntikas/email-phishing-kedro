"""
This is a boilerplate pipeline 'evaluation'
generated using Kedro 1.9.0
"""
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]
    cm = confusion_matrix(y_test, y_pred)
    auc = roc_auc_score(y_test, y_prob)
    report = classification_report(y_test, y_pred, digits=3)
    print(cm)
    print(report)
    print("ROC-AUC:", auc)
    return auc
def predict_emails(model, X):
    y_prob = model.predict_proba(X)[:, 1]
    predictions = (y_prob >= 0.10).astype(int)
    return predictions
def evaluate_predictions(y_test, predictions):
    cm = confusion_matrix(y_test, predictions)
    report = classification_report(y_test, predictions, digits=3)
    print(cm)
    print(report)
    return report