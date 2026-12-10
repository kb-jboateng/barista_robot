import launch
import launch_ros.actions


def generate_launch_description():
    # Nodes
    chase_node = launch_ros.actions.Node(
        package='robot_chase',
        executable='robot_chase_executable',
        arguments=[],
        parameters=[{'use_sim_time': True}],
        output='screen',
    )

    return launch.LaunchDescription([
        chase_node
    ])