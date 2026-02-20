# cartesian_robot_tutorial

## Configuration

Once you have a URDF file, you can open the [MoveIt Setup Assistant](https://moveit.picknik.ai/main/doc/examples/setup_assistant/setup_assistant_tutorial.html) and import your URDF

To Start the MoveIt Setup Assistant

```bash
ros2 launch moveit_setup_assistant setup_assistant.launch.py
```

After this follow the instructions in [MoveIt Setup Assistant](https://moveit.picknik.ai/main/doc/examples/setup_assistant/setup_assistant_tutorial.html) to configure the cartesian_robot.

## Additional Changes

Using the moveit setup assistant on jazzy does not work out-of-the-box.

Once the config files are generated,

- cartesian_robot_tutorial/cartesian_robot_moveit_config/config/moveit_controllers.yaml
  Add at the end of the yaml:

```yaml
action_ns: follow_joint_trajectory
    default: true
```

- cartesian_robot_tutorial/cartesian_robot_moveit_config/config/joint_limits.yaml
  change the values from int to floating and add the acceleration limits:

Instead of:

```yaml
joint_limits:
  joint_name_1:
    has_velocity_limits: true
    max_velocity: 2
    has_acceleration_limits: false
    max_acceleration: 5
```

write

```yaml
joint_limits:
  joint_name_1:
    has_velocity_limits: true
    max_velocity: 2.0
    has_acceleration_limits: true
    max_acceleration: 5.0
```
