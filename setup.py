from setuptools import setup,find_packages
from typing import List

def get_requirements(file_path) -> List:
    '''
        This function will return the list of requirements
    '''
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace("\n"," ") for req in requirements]

    return requirements


setup(
    name='Credit Risk Predictor',
    version='0.0.1',
    author='Harshvardhan',
    author_email='harshzaat@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)