# Barista Robot Description

## Links
- name: base_link
    geometry_type: cylinder
- name: left_wheel
    geometry_type: cylinder
- name: right_wheel
    geometry_type: cylinder
- name: front_caster_wheel
    geometry_type: sphere
- name: back_caster_wheel
    geometry_type: sphere
- name: left_front_standoff_rod
    geometry_type: cylinder
- name: left_back_standoff_rod
    geometry_type: cylinder
- name: right_front_standoff_rod
    geometry_type: cylinder
- name: right_back_standoff_rod
    geometry_type: cylinder
- name: cupholder_tray
    geometry_type: cylinder


## Joints
- name: left_wheel_joint
    type: continuous
    parent_link: base_link
    child_link: left_wheel
- name: right_wheel_joint
    type: continuous
    parent_link: base_link
    child_link: right_wheel
- name: front_caster_joint
    type: continuous
    parent_link: base_link
    child_link: front_caster_wheel
- name: back_caster_joint
    type: continuous
    parent_link: base_link
    child_link: back_caster_wheel
- name: left_front_standoff_rod_joint
    type: fixed
    parent_link: base_link
    child_link: left_front_standoff_rod
- name: left_back_standoff_rod_joint
    type: fixed
    parent_link: base_link
    child_link: left_back_standoff_rod
- name: right_front_standoff_rod_joint
    type: fixed
    parent_link: base_link
    child_link: right_front_standoff_rod
- name: right_back_standoff_rod_joint
    type: fixed
    parent_link: base_link
    child_link: right_back_standoff_rod
- name: cupholder_tray_joint
    type: fixed
    parent_link: base_link
    child_link: cupholder_tray

## Plugins
- laser_scanner