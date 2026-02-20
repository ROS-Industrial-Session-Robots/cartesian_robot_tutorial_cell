# Cartesian Robot Tutorial with ROS 2 Jazzy

## Introduction

This tutorial guides you through building a simple Cartesian robot model using URDF and Xacro within the ROS 2 Jazzy environment. The goal is to help you understand how to describe a robot’s physical structure and simulate its behavior using ROS tools, and visualize it using RViz2.

A Cartesian robot moves linearly along the X, Y, and Z axes. It's commonly used in applications like 3D printing, CNC machines, and pick-and-place systems. Due to its straightforward design, it's ideal for beginners to learn the fundamentals of robot modeling. It also offers high reliability and precision in 3D operations.

In this tutorial, you’ll create a robot with a **prismatic joint**, where the link length is configurable via a Xacro parameter. This will teach you how to build **modular**, **adaptable** robot descriptions that are useful in more advanced scenarios. You’ll also set up **MoveIt** and integrate **Gazebo** for real-time simulation and motion planning.

### What You'll Learn

- Model robot kinematics using **URDF**
- Use **Xacro** to create reusable and configurable URDF files
- Add **meshes** to your robot model
- Launch and visualize your robot model in **RViz2**
- Generate a **MoveIt** configuration using the Setup Assistant
- Visualize and test **MoveIt** path planning
- Simulate the Cartesian robot in **Gazebo** and control it with MoveIt

*Keywords: URDF, Xacro, ros2_control, Moveit2, Gazebo Harmonic.*

## Installation

### 1. Using Docker

Inside the Dockerfile, set the USER_ID identic to your host USER_ID. Verify your host user id by typing `echo $UID` on a console.

```Dockerfile
11 ARG USER_ID=1001
```

Build the image from the docker folder:

```sh
docker compose -f compose.ros2_cartesian_robot_tutorial_jazzy.yaml build
```

Run the container:

```sh
docker compose -f compose.ros2_cartesian_robot_tutorial_jazzy.yaml up
```

Stop the container:

```sh
docker compose -f compose.ros2_cartesian_robot_tutorial_jazzy.yaml down
```

💡 Note: Run xhost +local:docker on the host before launching the container to allow GUI access.

### Using the devcontainer

1. Open VS Code

2. Run: `Ctrl+Shift+P` → `Dev Containers: Open Folder in Container`

3. Select the root folder cartesian_robot_tutorial.

4. VS Code will automatically build and attach to your container

### 2. Native installation (for Ubuntu 24.04)

upstream.repos

Install Gazebo harmonic <https://gazebosim.org/docs/harmonic/getstarted/>

## Tutorials

The tutorials to implement these packages can be found inside each packages.

### 📦 cartesian_robot_description

[URDF-XACRO tutorial](https://gitlab.cc-asp.fraunhofer.de/ipa326/ros_training_workspaces/cartesian_robot_tutorial/-/blob/main/cartesian_robot_description/cartesian_robot_description_tutorial.README.md?ref_type=heads)

To View the created robot launch:

```bash
ros2 launch cartesian_robot_description cartesian_robot_view.launch.py
```

### 📦 cartesian_robot_moveit_config

[Moveit setup tutorial](https://gitlab.cc-asp.fraunhofer.de/ipa326/ros_training_workspaces/cartesian_robot_tutorial/-/blob/main/cartesian_robot_moveit_config/cartesian_robot_moveit_README.md?ref_type=heads)

To understand the motion planning launch:

```bash
ros2 launch cartesian_robot_moveit_config demo.launch.py
```

### 📦 cartesian_robot_simulation_gz

[Gazebo-ROS2 control setup tutorial](https://gitlab.cc-asp.fraunhofer.de/ipa326/ros_training_workspaces/cartesian_robot_tutorial/-/tree/main/cartesian_robot_simulation_gz?ref_type=heads)

To visualise the cartesian_robot with Gazebo sim and MoveIt launch:

```bash
ros2 launch cartesian_robot_simulation_gz cartesian_sim_moveit.launch.py
```

## Contributing

This repository uses pre-commit for code formatting. This program has to be setup locally and installed inside the repository. For this execute in the repository folder following commands:

```sh
sudo apt install -y pre-commit
pre-commit install
```

The check are automatically executed before each commit. This helps you to always commit well formatted code. To run all the checks manually use pre-commit run -a command. For the other options check pre-commit --help.
