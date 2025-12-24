from setuptools import setup
import os
from glob import glob

package_name = 'robot_vla_msgs'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'action'), glob('action/*.action')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='user',
    maintainer_email='user@todo.todo',
    description='Custom ROS 2 action and message definitions for VLA robotics.',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'vla_action_servers = robot_vla_msgs.action_servers:main',
            'plan_executor = robot_vla_msgs.plan_executor:main',
            'mock_perception_service = robot_vla_msgs.mock_perception_service:main',
        ],
    },
)
