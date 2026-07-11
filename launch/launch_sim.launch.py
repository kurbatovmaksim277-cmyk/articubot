import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():

    package_name = "articubot_one"
    package_share = get_package_share_directory(package_name)

    # Публикация robot_description и TF робота
    rsp = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                package_share,
                "launch",
                "rsp.launch.py",
            )
        ),
        launch_arguments={
            "use_sim_time": "true",
            "use_ros2_control": "false",
        }.items(),
    )

    gazebo_params_file = os.path.join(
        package_share,
        "config",
        "gazebo_params.yaml",
    )

    # Запуск Gazebo
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory("gazebo_ros"),
                "launch",
                "gazebo.launch.py",
            )
        ),
        launch_arguments={
            "extra_gazebo_args":
                "--ros-args --params-file " + gazebo_params_file,
        }.items(),
    )

    # Добавление робота в Gazebo
    spawn_entity = Node(
        package="gazebo_ros",
        executable="spawn_entity.py",
        name="spawn_entity",
        output="screen",
        arguments=[
            "-topic",
            "robot_description",
            "-entity",
            "my_bot",
            "-z",
            "0.1",
        ],
    )

    return LaunchDescription([
        rsp,
        gazebo,
        spawn_entity,
    ])
