from setuptools import setup

package_name = 'my_robot_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), [
            os.path.join('launch', 'vslam_launch.py'),
            os.path.join('launch', 'nav2_humanoid_launch.py'),
            os.path.join('launch', 'vision_nav_mini_project.launch.py')
        ]),
        (os.path.join('share', package_name, 'nav2_config'), ['nav2_config/humanoid_nav2.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='user',
    maintainer_email='user@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'vslam_visualizer = my_robot_pkg.vslam_visualizer:main',
            'nav_goal_sender = my_robot_pkg.nav_goal_sender:main',
            'mini_project_manager = my_robot_pkg.mini_project_manager:main',
        ],
    },
)
