import os

from ament_index_python.packages import get_package_share_directory, get_package_prefix
from launch import LaunchDescription
from launch_ros.actions import Node, SetParameter

from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.substitutions import Command, PathJoinSubstitution, LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.parameter_descriptions import ParameterValue

from typing import List, Tuple, TypedDict

class RobotConfig(TypedDict):
    name: str
    color: str
    x: str
    y: str
    z: str
    yaw: str
    xacro_file_path: dict
    include_laser: bool

def generate_robot_config(config: RobotConfig) -> Tuple[Node, Node, List[str], Node]:
    robot_name = config['name']

    robot_description = ParameterValue(
        Command([
            "xacro ", config["xacro_file_path"], 
            " include_laser:=", config["include_laser"], 
            " robot_name:=", robot_name,
            " robot_color:=", config["color"]]),
        value_type=str)

    # Robot State Publisher
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher_node',
        output="screen",
        namespace=robot_name,
        parameters=[{
            'frame_prefix' : robot_name + "/",
            'robot_description' : robot_description
        }]
    )

    # Spawn Robot
    spawn_robot = Node(
        package="ros_gz_sim",
        executable="create",
        name="barista_robot_spawn",
        arguments=[
            "-name", robot_name,
            "-allow_renaming", "true",
            "-topic", robot_name + "/robot_description",
            "-x", config["x"],
            "-y", config["y"],
            "-z", config["z"],
            "-Y", config["yaw"],
        ],
        output="screen",
    )

    bridges = ["/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist",
            "/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry",
            "/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan",
            "/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model"]
    
    static_tf_pub = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='static_transform_publisher_' + robot_name + "_odom",
        output='screen',
        arguments=[
            '--x', config["x"],
            '--y',  config["y"],
            '--z', '0',
            '--roll', '0',
            '--pitch', '0',
            '--yaw', config["yaw"],
            '--frame-id', 'cafeteria',
            '--child-frame-id', f"{robot_name}/odom",
        ],
    )

    return robot_state_publisher, spawn_robot, [robot_name + bridge for bridge in bridges], static_tf_pub

def generate_launch_description():

    ####### DATA INPUT ##########
    xacro_file = "barista_robot_model.urdf.xacro"
    package_description = "barista_robot_description"

    ####### DATA INPUT END ##########
    package_directory = get_package_share_directory(package_description)
    gz_sim_pkg = get_package_share_directory("ros_gz_sim")

    # RVIZ Configuration
    rviz_config_dir = os.path.join(package_directory, 'rviz', 'two_robots_urdf_vis.rviz')

    rviz_node = Node(
            package='rviz2',
            executable='rviz2',
            output='screen',
            name='rviz_node',
            parameters=[{'use_sim_time': True}],
            arguments=['-d', rviz_config_dir])
    
    # Gazebo
    install_dir_path = (get_package_prefix(package_description) + "/share")
    gazebo_models_path = os.path.join(package_directory, "models")
    meshes_path = os.path.join(package_directory, "meshes")
    gazebo_resource_paths = [install_dir_path, gazebo_models_path, meshes_path]
    if "GZ_SIM_RESOURCE_PATH" in os.environ:
        for resource_path in gazebo_resource_paths:
            if resource_path not in os.environ["GZ_SIM_RESOURCE_PATH"]:
                os.environ["GZ_SIM_RESOURCE_PATH"] += (':' + resource_path)
    else:
        os.environ["GZ_SIM_RESOURCE_PATH"] = (':'.join(gazebo_resource_paths))
    
    # Setup to launch the simulator and Gazebo world
    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gz_sim_pkg, 'launch', 'gz_sim.launch.py')),
            launch_arguments={'gz_args': [
            '-r ',  # <-- start unpaused
            PathJoinSubstitution([package_directory, 'worlds', 'empty.world'])
        ]}.items(),
    )

    declare_include_laser = DeclareLaunchArgument("include_laser", default_value="true")

    # convert XACRO file into URDF
    xacro_file_path = os.path.join(package_directory, 'xacro', xacro_file)
  
    # Rick Robot
    rsp_robot1, spawn_robot1, robot1_bridges, stfpub_robot1 = generate_robot_config({
        "name": "rick",
        "color": "red",
        "x": "0.0",
        "y": "-0.5",
        "z": "0.2",
        "yaw": "3.14",
        "xacro_file_path": xacro_file_path,
        "include_laser": LaunchConfiguration("include_laser")
    })

    # Morty Robot
    rsp_robot2, spawn_robot2, robot2_bridges, stfpub_robot2 = generate_robot_config({
        "name": "morty",
        "color": "blue",
        "x": "0.0",
        "y": "0.5",
        "z": "0.2",
        "yaw": "3.14",
        "xacro_file_path": xacro_file_path,
        "include_laser": LaunchConfiguration("include_laser")
    })

    # ROS-Gazebo Bridge
    gz_bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        name="gz_bridge",
        arguments=[
            "/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V",
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
            *robot1_bridges,
            *robot2_bridges,
        ],
        output="screen",
    )

    # create and return launch description object
    return LaunchDescription(
        [            
            SetParameter(name="use_sim_time", value=True),
            declare_include_laser,
            gz_sim,
            rsp_robot1,
            spawn_robot1,
            stfpub_robot1,
            rsp_robot2,
            spawn_robot2,
            stfpub_robot2,
            rviz_node,
            gz_bridge
        ]
    )