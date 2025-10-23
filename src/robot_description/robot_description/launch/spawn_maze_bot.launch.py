from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg_share = get_package_share_directory('robot_description')
    urdf_path = os.path.join(pkg_share, 'urdf', 'maze_bot.urdf.xacro')
    world_path = os.path.join(pkg_share, 'worlds', 'maze_world.sdf')

    return LaunchDescription([
        # Start Gazebo Harmonic with the maze world
        ExecuteProcess(
            cmd=['gz', 'sim', world_path, '-v', '4'],
            output='screen'
        ),

        # Publish robot description
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': open(urdf_path).read()}]
        ),

        # Spawn robot into the maze
        Node(
            package='ros_gz_sim',
            executable='create',
            arguments=['-name', 'maze_bot', '-string', open(urdf_path).read()],
            output='screen'
        ),
    ])

