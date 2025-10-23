from setuptools import setup
import os
from glob import glob

package_name = 'robot_description'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        # Include package.xml
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        
        # Install launch, urdf, and world files
        (os.path.join('share', package_name, 'launch'), glob('robot_description/launch/*.py')),
        (os.path.join('share', package_name, 'urdf'), glob('robot_description/urdf/*')),
        (os.path.join('share', package_name, 'worlds'), glob('robot_description/worlds/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='vishal',
    maintainer_email='vishal@todo.todo',
    description='Maze solving robot URDF and launch files',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [],
    },
)

