# Cartesian Robot Simulation with MoveIt and Gazebo

This project demonstrates how to build and simulate a simple Cartesian robot using **ROS2**, **Gazebo**, and **MoveIt**.

A Cartesian robot moves in straight lines along the X, Y, and Z axes. It's commonly used in applications like 3D printing and pick-and-place systems.

## What This Project Includes

- **URDF Model** of a 3-axis Cartesian robot
- **MoveIt Setup** for motion planning and visualization in RViz
- **Gazebo Simulation** to test robot movement and control

## Features

- Launch the robot in a Gazebo world
- Plan and execute simple motions using MoveIt
- Visualize robot state and trajectories in RViz
- Control the robot using ROS controllers

## Requirements

- ROS2 jazzy
- Gazebo
- MoveIt
- `ros2_control` packages

## Configuration

## 1. move_group.launch.py

After generating the initial MoveIt configuration using the MoveIt Setup Assistant, the `move_group.launch.py` file was modified to enable simulated time from Gazebo.

### What Was Changed

**File Modified:**
`cartesian_robot_moveit_config/launch/move_group.launch.py`

**Reason:**
By default, the `move_group.launch.py` does not include the `use_sim_time` parameter. This parameter is necessary for synchronizing MoveIt with the Gazebo simulation clock. Without this, planning and execution may behave inconsistently during simulation.

#### Original code

```bash
from moveit_configs_utils import MoveItConfigsBuilder
from moveit_configs_utils.launches import generate_move_group_launch


def generate_launch_description():
    moveit_config = MoveItConfigsBuilder("cartesian_robot", package_name="cartesian_robot_moveit_config").to_moveit_configs()
    return generate_move_group_launch(moveit_config)
````

#### Modified Code

 ```bash
from moveit_configs_utils import MoveItConfigsBuilder
from moveit_configs_utils.launches import generate_move_group_launch
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import SetParameter

def generate_launch_description():
    use_sim_time = LaunchConfiguration("use_sim_time")

    moveit_config = (
        MoveItConfigsBuilder("cartesian_robot", package_name="cartesian_robot_moveit_config")
        .to_moveit_configs()
    )


    moveit_launch = generate_move_group_launch(moveit_config)

    set_sim_time_param = SetParameter(name="use_sim_time", value=use_sim_time)

    return LaunchDescription([
        DeclareLaunchArgument(
            "use_sim_time",
            default_value="true",
            description="Use simulation (Gazebo) clock if true.",
        ),
        set_sim_time_param,
    ] + moveit_launch.entities)

 ```

## 2. Create `cartesian_urdf_gz_sim.xacro` for Gazebo Simulation Based on the Original Description File

To enable simulation in Gazebo, the original `cartesian_urdf.xacro` inside `cartesian_robot_description/urdf` was modified and extended. The resulting file, `cartesian_urdf_gz_sim.xacro` is created under  `cartesian_robot_simulation_gz/urdf`, includes the necessary changes for ROS2 control integration, Gazebo plugins, and simulated environment setup.

### Changes made

#### 1. Addition of `ground_plane` link and joint

```bash
<link name="ground_plane">
  ...
</link>

<joint name="ground_plane_joint" type="fixed">
  ...
</joint>

```

#### Reason

This Provide a visible and collidable ground in Gazebo and it is useful for simulation context because if not the robots appear floating without a reference ground.

#### 2. Addition of `<ros2_control>` block

```bash
<ros2_control name="GazeboSimSystem" type="system">
  ...
</ros2_control>

```

#### Reason

This defines control interfaces for joints using ros2_control. This enabled robot to receive position commands (via MoveIt2). It also specifies command/state interfaces, joint effort, velocity settings for the robot.

#### 3. Command & State Interfaces for Joints

```bash
<joint name="prismatic_joint_1">
  <command_interface name="position">
    ...
  </command_interface>
  ...
</joint>

```

#### Reason

This helps toefines how each joint is controlled and monitored (position/velocity/effort).We need this so that ROS2 controllers (like JointStateBroadcaster, JointTrajectoryController)function properly.

#### 4. Inclusion of Gazebo plugin

```bash
  <gazebo>
    <plugin filename="gz_ros2_control-system" name="gz_ros2_control::GazeboSimROS2ControlPlugin">
      <parameters>$(find cartesian_robot_moveit_config)/config/ros2_controllers.yaml</parameters>
    </plugin>
  </gazebo>

```

#### Reason

This loads the plugin that connects the robot model with Gazebo’s internal control system. Without this plugin, the robot in Gazebo will not react to any commands sent from ROS2 controllers. It is essential for enabling control over the robot during simulation.

## 3. Create `cartesian_sim_control.launch.py` and `cartesian_sim_moveit.launch.py` Launch files

create `cartesian_sim_control.launch.py` and `cartesian_sim_moveit.launch.py` under `catesian_robot_simulation_gz/launch` .

### `cartesian_sim_control.launch.py`

This launch file is designed to bring up the Cartesian robot in Gazebo simulation with full integration of:

- URDF/Xacro robot description
- ROS 2 control (controllers, joint spawners)
- Robot state publishing
- RViz visualization
- Gazebo GUI
- Clock bridge between ROS2 and Gazebo

### `cartesian_sim_moveit.launch.py`

This launch file brings together two major components of the robot stack for simulation:

- Robot Control in Gazebo
- Motion Planning via MoveIt 2

It combines:

- `cartesian_sim_control.launch.py` (responsible for simulation and controllers)
- `move_group.launch.py` under `cartesian_robot_moveit_config/launch/` (responsible for MoveIt planning pipeline)

## 4. Add all required dependencies in `package.xml`

```bash
  <build_depend>control_msgs</build_depend>
  <build_depend>geometry_msgs</build_depend>
  <build_depend>rclcpp</build_depend>
  <build_depend>rclcpp_action</build_depend>
  <build_depend>std_msgs</build_depend>

  <exec_depend>ament_index_python</exec_depend>
  <exec_depend>geometry_msgs</exec_depend>
  <exec_depend>launch_ros</exec_depend>
  <exec_depend>launch</exec_depend>
  <exec_depend>rclcpp</exec_depend>
  <exec_depend>robot_state_publisher</exec_depend>
  <exec_depend>ros_gz_bridge</exec_depend>
  <exec_depend>ros_gz_sim</exec_depend>
  <exec_depend>ros2launch</exec_depend>
  <exec_depend>std_msgs</exec_depend>
  <exec_depend>xacro</exec_depend>

  <!-- ros2_control -->
  <depend>ros2_control_cmake</depend>
  <depend>controller_manager</depend>
  <exec_depend>control_msgs</exec_depend>
  <exec_depend>effort_controllers</exec_depend>
  <exec_depend>gz_ros2_control</exec_depend>
  <exec_depend>hardware_interface</exec_depend>
  <exec_depend>imu_sensor_broadcaster</exec_depend>
  <exec_depend>joint_state_broadcaster</exec_depend>
  <exec_depend>joint_trajectory_controller</exec_depend>
  <exec_depend>ros2controlcli</exec_depend>
  <exec_depend>velocity_controllers</exec_depend>


  <exec_depend>cartesian_robot_description</exec_depend>
  <exec_depend>cartesian_robot_moveit_config</exec_depend>
```

Ensure to add all these depencies under `catesian_robot_simulation_gz/package.xml` so as to have the simulation working with Gazebo and MoveIt.

## 5. Add package depencies in CMakeLists.txt

Under `catesian_robot_simulation_gz/CMakeLists.txt` ensure to add the below package depencies.

```bash
find_package(cartesian_robot_description REQUIRED)
find_package(cartesian_robot_moveit_config REQUIRED)
```

## How to Run

Once all the above changes have been implemented, build the package outside the `src` folder

``` bash
colcon build --symlink-install
source install/setup.bash
```

Launching the robot:

```bash
ros2 launch cartesian_robot_simulation_gz cartesian_sim_moveit.launch.py
```

This launches the Gazebo and Rviz and now Rviz can be used for motion planning with help of MoveIt and the changes can be seen realtime in gazebo.

#### Gazebo GUI

![LINk](../cartesian_robot_simulation_gz/config/gazebo.png)

#### RViz

![LINk](../cartesian_robot_simulation_gz/config/Rviz.png)
