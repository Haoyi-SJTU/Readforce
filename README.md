# Force Sensor Reader

A Python script for reading force sensor data via serial communication in float format.

## Features

- Reads force sensor data in float format
- Configurable serial port parameters
- Timestamped data

## Hardware Requirements

- Force sensor with compatible serial interface
- USB-to-serial adapter
- Connection to computer via specified serial port

## Configuration

1. Install Python 3.8 or higher version
2. Install the required package:
   ```bash
   pip install pyserial
   ```

3. modify the following parameters in `force_sensor.py`:

   ```python
   port = '/dev/ttyUSB0'  # Change to your actual serial port
   baudrate = 19200
   bytesize = serial.EIGHTBITS
   parity = serial.PARITY_NONE
   stopbits = serial.STOPBITS_ONE
   timeout = 1
   ```

   The script includes predefined command frames for reading sensor data:
   - `port1_float`: Read channel 1 measurement value in float format
   - `port1_long`: Read channel 1 measurement value in long format 


4. Connect your force sensor to the computer. This project is verified on DYMH -103 Force Sensor.  
5. Verify the correct serial port name
6. Run
   ```bash
   python force_sensor.py
   ```

### Output Format
The script outputs data in the following format:
```
time [timestamp] force [value] N
```

Example:
```
time 123.456     force 12.34 N
```

## Troubleshooting

### Common Issues
1. **Port not found**: Verify the correct port name and connection
2. **No response**: Check baud rate and sensor configuration
3. **Permission denied**: Ensure read/write permissions for the serial port

### Error Messages
The script includes exception handling for:
- Serial communication errors
- Timeout errors
- Data parsing errors

## Notes

- The timestamp is calculated relative to a base value (1748000000) for readability
- The force conversion factor (9.7954) may need adjustment for specific sensors
- Press `Ctrl+C` to gracefully exit the program

## License

This script is provided as-is for educational and experimental purposes.
