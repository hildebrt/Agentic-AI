from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT = '-e .'

def get_requirements(file_path:str)-> List[str]:
    '''
    This function will return a list of requirements.
    '''
    requirements:List[str]=[]

    try:
        with open(file_path, 'r') as file_obj:
            requirements=file_obj.readlines()
            requirements = [req.replace("\n", "") for req in requirements]

            if HYPHEN_E_DOT in requirements:
                requirements.remove(HYPHEN_E_DOT)
        
         
    except FileNotFoundError:
        print("requirements.txt file not found.")

    return requirements


setup(
    name='AI_TRIP_PLANNER',
    version='0.0.1',
    author='Tom',
    author_email='t1manster@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')

)
