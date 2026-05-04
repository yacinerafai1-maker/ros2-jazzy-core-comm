from setuptools import find_packages, setup
package_name = 'my_robot_package'
setup(
    name=package_name, version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[('share/ament_index/resource_index/packages', ['resource/' + package_name]), ('share/' + package_name, ['package.xml'])],
    install_requires=['setuptools'], zip_safe=True, maintainer='Yacine Rafai',
    description='ROS2 Jazzy Python Project', license='Apache-2.0',
    entry_points={'console_scripts': ['talker = my_robot_package.publisher_node:main', 'listener = my_robot_package.subscriber_node:main']},
)
