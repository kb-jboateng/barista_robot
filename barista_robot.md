# Barista Robot Description

## Links
| name | geometry_type | color | mass (kg) |
|------|---------------|-------|-----------|
| base_link | - | - | - |
| robot_base | cylinder | blue | 5.0 |
| left_wheel | cylinder | grey | 0.3 |
| right_wheel | cylinder | grey | 0.3 |
| front_caster_wheel | sphere | blue | 0.1 |
| back_caster_wheel | sphere | blue | 0.1 |
| left_front_standoff_rod | cylinder | grey | 0.1 |
| left_back_standoff_rod | cylinder | grey | 0.1 |
| right_front_standoff_rod | cylinder | grey | 0.1 |
| right_back_standoff_rod | cylinder | grey | 0.1 |
| cup_holder_tray | cylinder | blue | 1.0 |

## Visual
Drawing dimensions 356mm and 320mm are diameters, rod 20mm is a diameter.
- name: robot_base
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    geometry: 
        cylinder: l = 155mm, r = 178mm
    color: blue
- name: left_wheel
    origin:
        xyz: 0 0 0
        rpy: 1.5708 0 0
    geometry: 
        cylinder: l = 20.6mm, r = 35.2mm
    color: grey
- name: right_wheel
    origin:
        xyz: 0 0 0
        rpy: 1.5708 0 0
    geometry: 
        cylinder: l = 20.6mm, r = 35.2mm
    color: grey
- name: front_caster_wheel
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    geometry: 
        sphere: r = 17.6mm
    color: blue
- name: back_caster_wheel
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    geometry: 
        sphere: r = 17.6mm
    color: blue
- name: left_front_standoff_rod
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    geometry: 
        cylinder: l = 220mm, r = 10mm
    color: grey
- name: left_back_standoff_rod
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    geometry: 
        cylinder: l = 220mm, r = 10mm
    color: grey
- name: right_front_standoff_rod
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    geometry: 
        cylinder: l = 220mm, r = 10mm
    color: grey
- name: right_back_standoff_rod
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    geometry: 
        cylinder: l = 220mm, r = 10mm
    color: grey
- name: cup_holder_tray
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    geometry: 
        cylinder: l = 90mm, r = 160mm
    color: blue

## Joints
- name: robot_base_joint
    type: fixed
    parent: base_link
    child: robot_base
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
- name: left_wheel_joint
    type: continuous
    parent: robot_base
    child: left_wheel
    axis: 0 1 0
    origin:
        xyz: 0 0.15 -0.0775
        rpy: 0 0 0
- name: right_wheel_joint
    type: continuous
    parent: robot_base
    child: right_wheel
    axis: 0 1 0
    origin:
        xyz: 0 -0.15 -0.0775
        rpy: 0 0 0
- name: front_caster_wheel_joint
    type: fixed
    parent: robot_base
    child: front_caster_wheel
    origin:
        xyz: 0.13 0 -0.0951
        rpy: 0 0 0
- name: back_caster_wheel_joint
    type: fixed
    parent: robot_base
    child: back_caster_wheel
    origin:
        xyz: -0.13 0 -0.0951
        rpy: 0 0 0
- name: left_front_standoff_rod_joint
    type: fixed
    parent: robot_base
    child: left_front_standoff_rod
    origin:
        xyz: 0.10 0.125 0.1875
        rpy: 0 0 0
- name: left_back_standoff_rod_joint
    type: fixed
    parent: robot_base
    child: left_back_standoff_rod
    origin:
        xyz: -0.10 0.125 0.1875
        rpy: 0 0 0
- name: right_front_standoff_rod_joint
    type: fixed
    parent: robot_base
    child: right_front_standoff_rod
    origin:
        xyz: 0.10 -0.125 0.1875
        rpy: 0 0 0
- name: right_back_standoff_rod_joint
    type: fixed
    parent: robot_base
    child: right_back_standoff_rod
    origin:
        xyz: -0.10 -0.125 0.1875
        rpy: 0 0 0
- name: cup_holder_tray_joint
    type: fixed
    parent: robot_base
    child: cup_holder_tray
    origin:
        xyz: 0 0 0.3425
        rpy: 0 0 0


## Inertial
- name: robot_base
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    mass: 5.0
    inertia:
        ixx: 0.049615
        iyy: 0.049615
        izz: 0.07921
        ixy: 0.0
        ixz: 0.0
        iyz: 0.0
- name: left_wheel / right_wheel
    origin:
        xyz: 0 0 0
        rpy: 1.5708 0 0
    mass: 0.3
    inertia:
        ixx: 0.00010354
        iyy: 0.00010354
        izz: 0.00018586
        ixy: 0.0
        ixz: 0.0
        iyz: 0.0
- name: front_caster_wheel / back_caster_wheel
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    mass: 0.1
    inertia:
        ixx: 0.00001239
        iyy: 0.00001239
        izz: 0.00001239
        ixy: 0.0
        ixz: 0.0
        iyz: 0.0
- name: left_front / left_back / right_front / right_back standoff_rod
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    mass: 0.1
    inertia:
        ixx: 0.00040583
        iyy: 0.00040583
        izz: 0.000005
        ixy: 0.0
        ixz: 0.0
        iyz: 0.0
- name: cup_holder_tray
    origin:
        xyz: 0 0 0
        rpy: 0 0 0
    mass: 1.0
    inertia:
        ixx: 0.007075
        iyy: 0.007075
        izz: 0.0128
        ixy: 0.0
        ixz: 0.0
        iyz: 0.0


## Inertia calculations
### Box
ixx = (1/12) * mass * (y*y + z*z)
ixy = 0.0
ixz = 0.0
iyy = (1/12) * mass * (x*x + z*z)
iyz = 0.0
izz = (1/12) * mass * (x*x + y*y)

### Sphere
ixx = (2/5) * mass * (radius*radius)
ixy = 0.0
ixz = 0.0
iyy = (2/5) * mass * (radius*radius)
iyz = 0.0
izz = (2/5) * mass * (radius*radius)

### Cylinder
ixx = (1/12) * mass * (3*radius*radius + length*length)
ixy = 0.0
ixz = 0.0
iyy = (1/12) * mass * (3*radius*radius + length*length)
iyz = 0.0
izz = (1/2) * mass * (radius*radius)
