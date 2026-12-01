import logging

logger=logging.getLogger('prediction')
logger.setLevel(logging.INFO)

file_handler=logging.FileHandler('prediction.log')
logger.addHandler(file_handler)
logger.info('prediction completed')


from logging_config import get_logger
prediction_logger=get_logger('prediction')
model_logger=get_logger('model')

prediction_logger.info('prediction completed')
model_logger.info('Model loaded successfully')

root_logger = logging.getLogger()

print("Prediction logger:", prediction_logger)
print("Model logger:", model_logger)

print("Root handlers:", root_logger.handlers)