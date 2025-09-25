##Prerequisite
##!pip install sagemaker-mlflow

##Run the MLFlow code, by replacing the AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, and arn from the below code-

import mlflow
import os
os.environ['AWS_ACCESS_KEY_ID']='<AWS_ACCESS_KEY_ID>'
os.environ['AWS_SECRET_ACCESS_KEY']= '<AWS_SECRET_ACCESS_KEY>'

arn = "<mlflow-tracker-arn>"

try:
mlflow.set_tracking_uri(arn)
mlflow.set_experiment("Default")
with mlflow.start_run():
    mlflow.log_param("test_size", 0.2)
    mlflow.log_param("random_state", 42)
    mlflow.log_param("model_type", "LinearRegression")
	except Exception as e:
		logger.error(f”Failed to set tracking URI: {e}”)
