## Author: Adam Houtenville
## Contributors: ***Add Your Name Here if You Contributed***

## Project Houtenville
A Python driver (translated from VL53L0X for Arduino library by Kevin Pololu*) for the VL53L0X time-of-flight sensor focused on continuous ranging and address management.

## Overview
This repository contains a minimal VL53L0X driver and demonstrations for continuous ranging mode and I2C address updates. The main goal of the project is to increase python support by adding smbus compatibility. The secondary goal is to give a starting point for people interested in this kind of development. To that end areas for contribution have been intentionally left open.

## Features
- Continuous Ranging Mode
  - Supports continuous measurement operation for the VL53L0X.
- Address Update Support
  - Includes tests and code for updating the sensor's I2C address.
- Test examples
  - Contains example test files for the core behaviors currently implemented.

## Project Structure
The repository is organized to keep the driver and tests together under `Main`.

Main/
- `VL53L0X.py` - Main Python driver for the VL53L0X sensor.
- Tests/
      - `continuous_mode_test.py` - Demo of continuous ranging mode
      - `addr_update_test.py` - Demo for the I2C address updates.

Documents/
- `README.md` - Project documentation and contribution guidance.
- `LICENSE.txt` - License information for the project.

> Note: The tree above reflects the current repository structure and focuses on the files currently present.

## Contribution Guidelines
1. Fork the repository.
2. Create a new branch named for your feature or bugfix (for example `feature/single-shot-mode`).
3. Add or update code in `Main/VL53L0X.py` and add tests in `Main/Tests`.
4. Write clear commit messages describing what changed and why.
5. Open a pull request with a summary of the work, any assumptions, and any test evidence.
6. Include updated documentation when a behavior or API changes.
7. Include evidence of the change working as intended
   a. .mp4 video files or .mp


## Areas for Contribution
These are useful places to contribute next:

- **Single-Shot Mode**
  - Add support for VL53L0X single-shot ranging in `Main/VL53L0X.py`.
  - Add tests validating one-off measurement requests and returned distance values.
- **Type Annotations and Docstrings**
  - Add full Python type hints across the driver and tests.
  - Document public functions and classes with clear docstrings.
  - Improve existing comments and API descriptions.


## Documentation Outline
Use this outline when documenting changes or new features:

1. Purpose
   - Why the change was made.
   - What problem or limitation it solves.
2. Scope
   - Which files and modules were affected.
   - What behavior changed.
3. Usage
   - Example usage of the new or updated API.
   - Any configuration values or parameters.
4. Testing
   - What tests were added or updated.
   - How to run the tests.


Example documentation note:

- Added `single_shot()` to `Main/VL53L0X.py`.
- Created `Main/Tests/single_shot_test.py`.
- Updated README with usage example and contribution details.



