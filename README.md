# Dobot Pick and Place

Keyboard-based teleoperation control for the Dobot Magician robotic arm.

## Features
- Manual robot control using keyboard
- Predefined pick and drop poses
- Safe pose routing to avoid collisions
- Automatic gripper control

## Controls
↑  : Move to pick position  
↓  : Move to drop position  
H  : Move to home position  
O  : Open gripper  
C  : Close gripper  
Q  : Quit program

## Requirements
- Python 3
- pydobot
- keyboard
- pyserial

## Installation
pip install pydobot keyboard pyserial

## Run
python teleoperated_pick&place.py
