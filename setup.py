from setuptools import find_packages, setup
from typing import List


HYPEN_E_DOT = '-e .'


def get_requirements(file_path: str) -> List[str]:
    """Return a list of requirements from a requirements file.

    - strips line endings
    - ignores empty lines and comments
    - removes editable install entries like '-e .'
    """
    requirements: List[str] = []
    with open(file_path) as file_obj:
        lines = file_obj.readlines()
        requirements = [req.strip() for req in lines if req.strip() and not req.strip().startswith('#')]

        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)

    return requirements


setup(
    name='mlproject',
    version='0.0.1',
    author='ansh',
    author_email='anshv7802@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt'),
)