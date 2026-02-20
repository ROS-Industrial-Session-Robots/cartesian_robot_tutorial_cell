from moveit_configs_utils import MoveItConfigsBuilder
from moveit_configs_utils.launches import generate_move_group_launch
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import SetParameter


def generate_launch_description():
    use_sim_time = LaunchConfiguration("use_sim_time")

    moveit_config = MoveItConfigsBuilder(
        "cartesian_robot", package_name="cartesian_robot_moveit_config"
    ).to_moveit_configs()

    # Generate default MoveIt launch description
    moveit_launch = generate_move_group_launch(moveit_config)

    set_sim_time_param = SetParameter(name="use_sim_time", value=use_sim_time)

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "use_sim_time",
                default_value="true",
                description="Use simulation (Gazebo) clock if true.",
            ),
            set_sim_time_param,
        ]
        + moveit_launch.entities
    )
