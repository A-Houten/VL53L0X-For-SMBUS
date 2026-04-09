# Project Name
A short, clear description of what the project does and who it’s for.

## Overview
Explain the purpose of the project, the problem it solves, and the context someone needs to understand it. Keep this section high‑level and focused on what the project enables.

## Features
- Continuous Ranging Mode:
   The VL53L0X allows for both continuous and single shot ranging modes. This project only supports continuous mode.
- Multi Sensor Address Updates:
   The VL53L0X has a programmable I2C address. Some things to note are that it is not stored in NVM (shutting down the sensor will reset to default) and the default address is 0x29



## Project Structure
Provide a quick map of the repository so users can navigate it easily.

PROJECT-HOUTENVILLE
├── Main
   |--- VL53L0X.py               # Main driver
   |--- continuous_mode_test.py  # Test for continuous ranging mode
   |--- addr_update_test.py      # Test for address update function
├── docs/           # Documentation
├── tests/          # Automated tests (not implemented yet)
├── README.md       # Project documentation
└── LICENSE.txt     # License information
```

## Contributions
1. Fork the repository.
2. Create a new branch for your feature or fix.
3. Commit changes with clear messages.
4. Submit a pull request describing the update.
5. Provide evidence of change working
