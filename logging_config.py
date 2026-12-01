import logging
from pathlib import Path

LOG_DIR=Path('logs')
LOG_DIR.mkdir(exist_ok=True)

def get_logger(name:str) -> logging.Logger:
    logger= logging.getLogger(name)
    logger.setLevel(logging.INFO)

    root_logger=logging.getLogger()
    root_logger.setLevel(logging.INFO)

    if not any(isinstance(handler,logging.FileHandler) for handler in root_logger.handlers):#If there is no FileHandler among the handlers attached to the root logger
        
        file_handler=logging.FileHandler(LOG_DIR/'telco_churn.log',encoding='utf-8')
        formatter=logging.Formatter('%(asctime)s - %(levelname)s - %(name)s - %(message)s')
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)
        
    return logger

  
