# Parameter Server — Runtime Configurable Nodes (ROS2)

A ROS2 Python project demonstrating **runtime-configurable nodes using ROS2 Parameters**.

This project shows how to:

- Declare ROS2 parameters
- Load parameters from YAML files
- Change parameters while the node is running
- Validate parameter updates using callbacks
- Reject invalid parameter values dynamically

---

## Features

- Runtime configurable node
- Parameter declaration using `declare_parameter()`
- Read parameters using `get_parameter()`
- Parameter validation using `add_on_set_parameters_callback()`
- YAML configuration support
- Hot reloading using `ros2 param set`

---

## Parameters Used

| Parameter | Type | Description |
|------------|------|-------------|
| `robot_name` | String | Name of robot |
| `max_speed` | Double | Maximum robot speed |
| `loop_rate` | Integer | Loop execution rate |

---

## Project Structure

```text
third_project/
├── src/
│   └── parameter_server/
│       ├── config/
│       │   └── params.yaml
│       ├── parameter_server/
│       │   ├── __init__.py
│       │   └── parameter_node.py
│       ├── package.xml
│       ├── setup.py
│       └── setup.cfg
├── README.md
└── .gitignore
```

---

## Build Instructions

Go to workspace:

```bash
cd ~/third_project
```

Build:

```bash
colcon build
```

Source workspace:

```bash
source install/setup.bash
```

---

## Run Node (Default Parameters)

```bash
ros2 run parameter_server parameter_node
```

Expected output:

```text
Robot: Robo1 | Max Speed: 1.0 | Loop Rate: 1
```

---

## Run With YAML Configuration

Run node using parameters file:

```bash
ros2 run parameter_server parameter_node \
--ros-args \
--params-file ~/third_project/src/parameter_server/config/params.yaml
```

Example YAML:

```yaml
parameter_node:
  ros__parameters:
    robot_name: "ROSBot"
    max_speed: 1.2
    loop_rate: 2
```

---

## Runtime Parameter Change (Hot Reload)

Change parameter while node is running:

```bash
ros2 param set /parameter_node max_speed 1.5
```

Get parameter value:

```bash
ros2 param get /parameter_node max_speed
```

List parameters:

```bash
ros2 param list
```

Dump parameters:

```bash
ros2 param dump /parameter_node
```

---

## Parameter Validation

The node rejects:

```text
max_speed > 2.0
```

Example:

```bash
ros2 param set /parameter_node max_speed 3.0
```

Expected:

```text
Setting parameter failed
```

---

## Screenshots

Create a `screenshots/` folder and add images here.

Example:

```text
screenshots/
├── node_running.png
├── yaml_loading.png
└── hot_reload.png
```

Then include them like:

```md
### Node Running

![Node Running](screenshots/node_running.png)
```

---

## Technologies Used

- ROS2 Humble
- Python (`rclpy`)
- YAML Configuration
- ROS2 Parameters API

---

## Learning Outcomes

After completing this project, I learned:

- How ROS2 parameters work
- Runtime configuration without recompilation
- Parameter validation callbacks
- YAML-based configuration loading
- Dynamic parameter updates in ROS2

---

## Author

Bhushan Patil
