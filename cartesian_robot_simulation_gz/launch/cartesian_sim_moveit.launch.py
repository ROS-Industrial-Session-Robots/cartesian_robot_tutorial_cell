from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def launch_setup(context, *args, **kwargs):
    # Initialize Arguments
    controllers_file = LaunchConfiguration("controllers_file")
    description_file = LaunchConfiguration("description_file")
    moveit_launch_file = LaunchConfiguration("moveit_launch_file")
    use_sim_time = LaunchConfiguration("use_sim_time")

    cartesian_robot_control_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution(
                [
                    FindPackageShare("cartesian_robot_simulation_gz"),
                    "launch",
                    "cartesian_sim_control.launch.py",
                ]
            )
        ),
        launch_arguments={
            "controllers_file": controllers_file,
            "description_file": description_file,
            "launch_rviz": "true",
            "use_sim_time": use_sim_time,  # Optional: if your control launch accepts it
        }.items(),
    )

    cartesian_robot_moveit_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(moveit_launch_file),
        launch_arguments={
            "use_sim_time": use_sim_time,
            "launch_rviz": "true",
        }.items(),
    )

    return [cartesian_robot_control_launch, cartesian_robot_moveit_launch]


def generate_launch_description():
    declared_arguments = []

    declared_arguments.append(
        DeclareLaunchArgument(
            "use_sim_time",
            default_value="true",  # <- Ensures simulation time is always used
            description="Use simulation (Gazebo) clock if true.",
        )
    )

    declared_arguments.append(
        DeclareLaunchArgument(
            "controllers_file",
            default_value=PathJoinSubstitution(
                [
                    FindPackageShare("cartesian_robot_moveit_config"),
                    "config",
                    "ros2_controllers.yaml",
                ]
            ),
            description="Absolute path to YAML file with the controllers configuration.",
        )
    )

    declared_arguments.append(
        DeclareLaunchArgument(
            "description_file",
            default_value=PathJoinSubstitution(
                [
                    FindPackageShare("cartesian_robot_simulation_gz"),
                    "urdf",
                    "cartesian_urdf_gz_sim.xacro",
                ]
            ),
            description="URDF/XACRO description file (absolute path) with the robot.",
        )
    )

    declared_arguments.append(
        DeclareLaunchArgument(
            "moveit_launch_file",
            default_value=PathJoinSubstitution(
                [
                    FindPackageShare("cartesian_robot_moveit_config"),
                    "launch",
                    "move_group.launch.py",
                ]
            ),
            description="Absolute path for MoveIt launch file, part of a config package with robot SRDF/XACRO files.",
        )
    )

    return LaunchDescription(declared_arguments + [OpaqueFunction(function=launch_setup)])
