import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')



list_of_files = [
    'agent/__init__.py',
    'agent/agentic_workflow.py',
    'config/__init__.py',
    'config/config.yaml',
    'prompt_library/__init__.py',
    'tools/__init__.py',
    'tools/currency_conversion_tool.py',
    'tools/place_search_tool.py',
    'tools/weather_info_tool.py',
    'tools/arithmatic_op_tool.py',
    'tools/calculator_tool.py',
    'utils/__init__.py',
    'utils/model_loader.py',
    'utils/config_loader.py',
    'utils/currency_converter.py',
    'utils/calculator.py',
    'utils/place_info_search.py',
    'utils/save_to_document.py',
    'logger/logging.py',
    'logger/__init__.py',
    'exception/exceptionhandling.py',
    'exception/__init__.py',
    'notebook/experiments.ipynb',
    '.env',
    '.env.name',
    'app.py'

]


for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir !="":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f'Creating directory {filedir} for the file {filename}')

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, 'w') as f:
            pass
            logging.info(f'Creating empty file {filepath}')

    else:
        logging.info(f'{filename} already exist')
