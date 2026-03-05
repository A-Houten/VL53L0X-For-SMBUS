#(^_^(^_^)^_^)# Translation of the VL53L0X TOF Laser Sensor Library by Pololu
#(^_^(^_^)^_^)# https://github.com/pololu/vl53l0x-arduino/blob/master/VL53L0X.cpp
# VCSEL: Vertical  Cavity Surface Emitting Laser
    # Emits 940 nm light pulse
    # Higher period = More accurate | more time between readings
    # Lower period = Less accurate | Less Time
# Macro Clock Cycles
    # An arbitrary measurement of time
    # Must be decoded into microseconds to be used
# us = micro seconds

import smbus
import RPi.GPIO as GPIO
import time

# Constants
bus = smbus.SMBus(1)
Default_I2C_ADDR = 0x29


Pi_Compatible_Voltage = 2.8    # Define what voltage the sensor uses
                                # Defaults to 1.8 I think


#Default


# Registry
SYSRANGE_START                              = 0x00

SYSTEM_THRESH_HIGH                          = 0x0C
SYSTEM_THRESH_LOW                           = 0x0E

SYSTEM_SEQUENCE_CONFIG                      = 0x01
SYSTEM_RANGE_CONFIG                         = 0x09
SYSTEM_INTERMEASUREMENT_PERIOD              = 0x04

SYSTEM_INTERRUPT_CONFIG_GPIO                = 0x0A

GPIO_HV_MUX_ACTIVE_HIGH                     = 0x84

SYSTEM_INTERRUPT_CLEAR                      = 0x0B
RESULT_INTERRUPT_STATUS                     = 0x13
RESULT_RANGE_STATUS                         = 0x14
RESULT_RANGE_MM                             = 0x1E

RESULT_CORE_AMBIENT_WINDOW_EVENTS_RTN       = 0xBC
RESULT_CORE_RANGING_TOTAL_EVENTS_RTN        = 0xC0
RESULT_CORE_AMBIENT_WINDOW_EVENTS_REF       = 0xD0
RESULT_CORE_RANGING_TOTAL_EVENTS_REF        = 0xD4
RESULT_PEAK_SIGNAL_RATE_REF                 = 0xB6

ALGO_PART_TO_PART_RANGE_OFFSET_MM           = 0x28

I2C_SLAVE_DEVICE_ADDRESS                    = 0x8A

MSRC_CONFIG_CONTROL                         = 0x60

PRE_RANGE_CONFIG_MIN_SNR                    = 0x27
PRE_RANGE_CONFIG_VALID_PHASE_LOW            = 0x56
PRE_RANGE_CONFIG_VALID_PHASE_HIGH           = 0x57
PRE_RANGE_MIN_COUNT_RATE_RTN_LIMIT          = 0x64

FINAL_RANGE_CONFIG_MIN_SNR                  = 0x67
FINAL_RANGE_CONFIG_VALID_PHASE_LOW          = 0x47
FINAL_RANGE_CONFIG_VALID_PHASE_HIGH         = 0x48
FINAL_RANGE_CONFIG_MIN_COUNT_RATE_RTN_LIMIT = 0x44

PRE_RANGE_CONFIG_SIGMA_THRESH_HI            = 0x61
PRE_RANGE_CONFIG_SIGMA_THRESH_LO            = 0x62

PRE_RANGE_CONFIG_VCSEL_PERIOD               = 0x50
PRE_RANGE_CONFIG_TIMEOUT_MACROP_HI          = 0x51
PRE_RANGE_CONFIG_TIMEOUT_MACROP_LO          = 0x52

SYSTEM_HISTOGRAM_BIN                        = 0x81
HISTOGRAM_CONFIG_INITIAL_PHASE_SELECT       = 0x33
HISTOGRAM_CONFIG_READOUT_CTRL               = 0x55

FINAL_RANGE_CONFIG_VCSEL_PERIOD             = 0x70
FINAL_RANGE_CONFIG_TIMEOUT_MACROP_HI        = 0x71
FINAL_RANGE_CONFIG_TIMEOUT_MACROP_LO        = 0x72
CROSSTALK_COMPENSATION_PEAK_RATE_MCPS       = 0x20

MSRC_CONFIG_TIMEOUT_MACROP                  = 0x46

SOFT_RESET_GO2_SOFT_RESET_N                 = 0xBF
IDENTIFICATION_MODEL_ID                     = 0xC0
IDENTIFICATION_REVISION_ID                  = 0xC2

OSC_CALIBRATE_VAL                           = 0xF8

GLOBAL_CONFIG_VCSEL_WIDTH                   = 0x32
GLOBAL_CONFIG_SPAD_ENABLES_REF_0            = 0xB0
GLOBAL_CONFIG_SPAD_ENABLES_REF_1            = 0xB1
GLOBAL_CONFIG_SPAD_ENABLES_REF_2            = 0xB2
GLOBAL_CONFIG_SPAD_ENABLES_REF_3            = 0xB3
GLOBAL_CONFIG_SPAD_ENABLES_REF_4            = 0xB4
GLOBAL_CONFIG_SPAD_ENABLES_REF_5            = 0xB5

GLOBAL_CONFIG_REF_EN_START_SELECT           = 0xB6
DYNAMIC_SPAD_NUM_REQUESTED_REF_SPAD         = 0x4E
DYNAMIC_SPAD_REF_EN_START_OFFSET            = 0x4F
POWER_MANAGEMENT_GO1_POWER_FORCE            = 0x80

VHV_CONFIG_PAD_SCL_SDA__EXTSUP_HV           = 0x89

ALGO_PHASECAL_LIM                           = 0x30
ALGO_PHASECAL_CONFIG_TIMEOUT                = 0x30

VcselPeriodPreRange = 0
VcselPeriodFinalRange = 1

# These may need to be in the class
def write_byte_8(i2c_addr, byte_addr, byte):
    bus.write_byte_data(i2c_addr, byte_addr, byte)
    time.sleep(0.005)

# for 16-bit big-endian format data
def write_byte_16(i2c_addr, byte_addr, byte):


    # & 0xFF ensures only 8 bits are held
    high_byte = (byte >> 8) & 0xFF
    low_byte = byte & 0xFF
    byte_list = [high_byte, low_byte]

    bus.write_i2c_block_data(i2c_addr, byte_addr, byte_list)

# For 32-bit data to be written in big endian format
def write_byte_32(i2c_addr, byte_addr, byte):
    # Splits up the 32-bit data into its 8-bit parts
    byte1 = (byte >> 24) & 0xFF # Most Significant
    byte2 = (byte >> 16) & 0xFF
    byte3 = (byte >> 8) & 0xFF
    byte4 = byte & 0xFF # Least significant
    byte_list = [byte1, byte2, byte3, byte4] # Adds 8-bit data to a list in Big Endian Format

    bus.write_i2c_block_data(i2c_addr, byte_addr, byte_list) # Writes data in list to address


def read_byte_8(i2c_addr, byte_addr):
    return bus.read_byte_data(i2c_addr, byte_addr)

# for 16-bit big-endian format data
def read_byte_16(i2c_addr, byte_addr):
    # Converts data into 16-bit format by
    # creating two lists with half the data (high and low priority)
    # then shifting the first left by 8 positions and combining them
    data = bus.read_i2c_block_data(i2c_addr, byte_addr, 2)
    value = (data[0] << 8) | data[1]
    return value


GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)


# Turns gpio pin to low (xshut off - turn off sensor)
def gpio_low(gpio_pin):
    GPIO.output(gpio_pin, GPIO.LOW)

# Turns gpio pin to high (xshut on - turn on sensor)
def gpio_high(gpio_pin):
    GPIO.output(gpio_pin, GPIO.HIGH)


# Decodes VCSEL pulse period in PCKLS (Peripheral Clock Cycles)
    # Register Value -> PCKLS value
def decode_vcsel_period(reg_val):
    decoded_val = ((reg_val + 1) << 1)
    return decoded_val

# Encodes PCKLS value to registry value
    # PCKLS value -> Register value
def encode_vcsel_period(period_pclks):
    return (period_pclks >> 1) - 1


def calc_macro_period(vcsel_period_pclks):
    period = (((2304 * vcsel_period_pclks * 1655) + 500) // 1000)
    return period


# Errors
class InitError(Exception):
    pass
class SigRateError(Exception):
    pass
class TimingBudgetError(Exception):
    pass
class EncodeError(Exception):
    pass
class CalibrationRuntimeError(Exception):
    pass
class ReadRuntimeError(Exception):
    pass


# new_i2c_addr is the new address you want to give it
# this_sensor_xshut is the GPIO pin connected the sensors xshut pin
# all_sensor_xshut must be a list holding all sensor xshut GPIO pins
class VL53L0X:
    """
    VL53L0X Distance Sensor Driver
    This module provides a driver for the VL53L0X time-of-flight distance sensor.
    It handles I2C communication, sensor initialization, calibration, and range measurements.
    """
        """
        VL53L0X time-of-flight distance sensor driver.
        Manages communication with a VL53L0X sensor via I2C, including initialization,
        configuration, and distance measurement capabilities.
        """
        def __init__(self, this_sensor_xshut_pin, new_i2c_addr, volt, sig_rate_limit: float, io_timeout):
            """
            Initialize the VL53L0X sensor.
            Args:
                this_sensor_xshut_pin: GPIO pin object for sensor shutdown control
                new_i2c_addr (int): New I2C address to assign to the sensor
                volt: Voltage mode configuration for the sensor
                sig_rate_limit (float): Signal rate limit in MCPS (0-511.99)
                io_timeout (float): Timeout in milliseconds for sensor communication
            Raises:
                InitError: If no VL53L0X sensor is detected
                CalibrationRuntimeError: If calibration fails due to insufficient timeout
            """
            """
            Change the I2C address of the sensor.
            Must be called only when all GPIO pins are set to HIGH.
            Updates the sensor's I2C address to the new address specified during initialization.
            """
            """
            Set the signal rate limit for the sensor.
            Args:
                limit_mcps (float): Signal rate limit in micro clicks per second (0-511.99)
            Raises:
                SigRateError: If limit_mcps is outside the valid range
            """
            """
            Get the current signal rate limit.
            Returns:
                float: Signal rate limit in MCPS
            """
            """
            Get the VCSEL (Vertical Cavity Surface Emitting Laser) period.
            Args:
                period: Period type identifier (VcselPeriodPreRange or VcselPeriodFinalRange)
            Returns:
                int: Decoded VCSEL period value, or 255 if invalid period type
            """
            """
            Get the current sequence configuration.
            The sequence config is an 8-bit value representing the measurement process state:
            - Bit 0: Write as 1 to start measurement
            - Bit 1: 0 for single shot, 1 for continuous mode
            - Bit 2: Timed mode
            Returns:
                int: 8-bit sequence configuration value
            """
            """
            Set the measurement timing budget.
            The timing budget includes startup overhead, measurement period, and end overhead.
            Calculates and distributes the budget across pre-range and final-range phases.
            Args:
                budget_us (int): Total timing budget in microseconds
            Raises:
                TimingBudgetError: If requested budget is larger than the maximum allowed
            """
            """
            Get the current measurement timing budget.
            Returns:
                int: Total timing budget in microseconds
            """
            """
            Helper class to parse and store sequence step enable flags.
            Must be called after initializing sequence configuration.
            """
                """
                Parse sequence configuration flags.
                Args:
                    sequence_config (int): 8-bit sequence configuration value
                """
            """
            Helper class to calculate and store timeout values for each sequence step.
            Must be called after GetSequenceStepEnables.
            """
                """
                Calculate timeout values for all sequence steps.
                Args:
                    i2c_addr (int): I2C address of the sensor
                    parent_class: Parent VL53L0X instance for accessing helper methods
                    enables: GetSequenceStepEnables instance with step enable flags
                """
            """
            Decode a timeout value from encoded format.
            Converts from the sensor's encoded timeout format to macro clock cycles.
            Args:
                value (int): Encoded timeout value
            Returns:
                int: Decoded timeout in macro clock cycles
            """
            """
            Encode a timeout value to sensor format.
            Converts from macro clock cycles to the sensor's encoded timeout format.
            Args:
                timeout_mclks (int): Timeout in macro clock cycles
            Returns:
                int: Encoded timeout value
            Raises:
                EncodeError: If timeout_mclks is 0 or invalid
            """
        def start_continuous_ranging_mode(self, period_ms):
            """
            Start continuous ranging mode with specified measurement period.
            The sensor will continuously take range measurements at the specified interval.
            Args:
                period_ms (int): Time between measurements in milliseconds (0 for continuous)
            """
            """
            Stop continuous ranging mode and return to single-shot mode.
            """
            """
            Read the range measurement in continuous mode.
            Waits for a valid measurement result and returns the distance.
            Returns:
                int: Range measurement in millimeters
            Raises:
                ReadRuntimeError: If timeout occurs while waiting for measurement
            """
            """
            Convert timeout from macro clock cycles to microseconds.
            Args:
                timeout_period_m (int): Timeout in macro clock cycles
                vcsel_period_p (int): VCSEL period value
            Returns:
                float: Timeout in microseconds
            """
            """
            Convert timeout from microseconds to macro clock cycles.
            Args:
                timeout_period_us (float): Timeout in microseconds
                vscel_period_p (int): VCSEL period value
            Returns:
                float: Timeout in macro clock cycles
            """
        def perform_single_reference_calibration(self, vhv_init_byte):
            """
            Perform a single reference calibration cycle.
            Checks if the timeout is long enough to allow for communication between
            computer and sensor during calibration.
            Args:
                vhv_init_byte (int): VHV initialization byte (0x40 for VHV, 0x00 for phase)
            Returns:
                bool: True if calibration succeeded, False if timeout occurred
            """
    def __init__(self,
                this_sensor_xshut_pin,
                new_i2c_addr,
                volt,
                sig_rate_limit:float,
                io_timeout
    ):
        # Object Parameters
        self.xshut = this_sensor_xshut_pin
        self.i2c_addr = Default_I2C_ADDR
        self.new_addr = new_i2c_addr

        self.volt_mode = volt
        self.srl = sig_rate_limit
        self.stop_variable = read_byte_8(self.i2c_addr, 0x91)
        self.io_timeout = io_timeout # How long the sensor has to respond before an error is raised
        self.enables = ""
        self.timeouts = ""

        # Checks if this is actually a VL53L0X
        # If it isn't abort object construction
        if read_byte_8(self.i2c_addr, IDENTIFICATION_MODEL_ID) != 0xEE:
            raise InitError("No VL53L0X Found")

        # Change Voltage Mode to 2.8v
        # Better for raspberry pi
        trash_byte = read_byte_8(self.i2c_addr, VHV_CONFIG_PAD_SCL_SDA__EXTSUP_HV)
        write_byte_8(self.i2c_addr, VHV_CONFIG_PAD_SCL_SDA__EXTSUP_HV, trash_byte | 0x01)


        # "Set I2C standard mode"
        write_byte_8(self.i2c_addr, 0x88, 0x00)

        write_byte_8(self.i2c_addr, 0x80, 0x01)
        write_byte_8(self.i2c_addr, 0xFF, 0x01)
        write_byte_8(self.i2c_addr, 0x00, 0x00)
        self.stop_variable = read_byte_8(self.i2c_addr, 0x91)
        write_byte_8(self.i2c_addr, 0x00, 0x01)
        write_byte_8(self.i2c_addr, 0xFF, 0x00)
        write_byte_8(self.i2c_addr, 0x80, 0x00)

        # Disable limit checks
        trash_byte = read_byte_8(self.i2c_addr, MSRC_CONFIG_CONTROL)
        write_byte_8(self.i2c_addr, MSRC_CONFIG_CONTROL, trash_byte  | 0x12)

        # Sets signal rate limit
        self.set_sig_rate_limit(self.srl)

        write_byte_8(self.i2c_addr, SYSTEM_SEQUENCE_CONFIG, 0xFF)

        # No SPAD map loading here
        # Default tuning settings stored in NVM are used

        # Set interrupt confg to new sample ready
        write_byte_8(self.i2c_addr, SYSTEM_INTERRUPT_CONFIG_GPIO, 0x04)
        trash_byte = read_byte_8(self.i2c_addr, GPIO_HV_MUX_ACTIVE_HIGH)
        write_byte_8(self.i2c_addr, GPIO_HV_MUX_ACTIVE_HIGH, trash_byte & ~0x10)
        write_byte_8(self.i2c_addr, SYSTEM_INTERRUPT_CLEAR, 0x01)

        measurement_timing_budget = self.get_timing_budget()

        # Disable MSRC and TCC by default
        # MSRC = Minimum Signal Rate Check
        # TCC = Target Centre Check
        write_byte_8(self.i2c_addr, SYSTEM_SEQUENCE_CONFIG, 0xE8)

        self.set_timing_budget(measurement_timing_budget)


        # Check if timeout value is large enough to allow the sensor to respond
        write_byte_8(self.i2c_addr, SYSTEM_SEQUENCE_CONFIG, 0x01) # for vhv?
        if not self.perform_single_reference_calibration(0x40):
            raise CalibrationRuntimeError("Timeout is likely too small. The sensor did not have time to respond")
        write_byte_8(self.i2c_addr, SYSTEM_SEQUENCE_CONFIG, 0x01) # for phase?
        if not self.perform_single_reference_calibration(0x00):
            raise CalibrationRuntimeError("Timeout is likely too small. The sensor did not have time to respond")

        write_byte_8(self.i2c_addr, SYSTEM_SEQUENCE_CONFIG, 0xE8) # Restore previous config

        print("Yay It Initialized")




    # All GPIO pins must be set to HIGH before call
    def update_addr(self):

        # Change the sensors address to the new address
        write_byte_8(self.i2c_addr, I2C_SLAVE_DEVICE_ADDRESS, self.new_addr)
        self.i2c_addr = read_byte_8(self.new_addr, I2C_SLAVE_DEVICE_ADDRESS)



    # Set signal rate limit
    # in micro clicks per second
    def set_sig_rate_limit(self, limit_mcps):
        # Input validation
        if limit_mcps < 0 or limit_mcps > 511.99:
            raise SigRateError("Signal rate limit must be between 0 and 511")

        write_byte_16(self.i2c_addr, FINAL_RANGE_CONFIG_MIN_COUNT_RATE_RTN_LIMIT, int(limit_mcps * (1 << 7)))


    # returns the signal rate limit
    def get_sig_rate_limit(self):
        value = read_byte_16(self.i2c_addr, FINAL_RANGE_CONFIG_MIN_COUNT_RATE_RTN_LIMIT) / (1 << 7)
        return value


    def get_vcsel_period(self, period):

        if period == VcselPeriodPreRange:
            val = read_byte_8(self.i2c_addr, PRE_RANGE_CONFIG_VCSEL_PERIOD)
            decoded_val = decode_vcsel_period(val)
            return decoded_val

        if period == VcselPeriodFinalRange:
            val = read_byte_8(self.i2c_addr, FINAL_RANGE_CONFIG_VCSEL_PERIOD)
            decoded_val = decode_vcsel_period(val)
            return decoded_val

        # This returns a flag that can means the read did not return a valid value
        else:
            return 255


    # The sequence config is an 8-bit data thingy that represents where the sensor is in the measurement process
    # Bit 0: Write as 1 to start measurement
    # Bit 1: Write as 0 for single shot mode and 1 for continuous mode
    # Bit 2: Timed mode
    def get_sequence_config(self):

        sequence_config = read_byte_8(self.i2c_addr, SYSTEM_SEQUENCE_CONFIG)
        return sequence_config


    # The timing budget is the startup overhead + measurement period + end overhead
    def set_timing_budget(self, budget_us):
        StartOverhead = 1910  # Startup delay in micro seconds?
        EndOverhead = 960  # End lag in micro seconds?
        MsrcOverhead = 660
        TccOverhead = 590
        DssOverhead = 690
        PreRangeOverhead = 660
        FinalRangeOverhead = 550

        # Budget in Micro Seconds
        used_budget_us = StartOverhead + EndOverhead

        sequence_config = self.get_sequence_config()
        enables = self.GetSequenceStepEnables(sequence_config)
        timeouts = self.GetSequenceStepTimeouts(self.i2c_addr, self, enables)

        if enables.tcc == 1:
            used_budget_us += (timeouts.msrc_dss_tcc_us + TccOverhead)
        if enables.dss == 1:
            used_budget_us += 2 * (timeouts.msrc_dss_tcc_us + DssOverhead)
        if enables.msrc == 1:
            used_budget_us += (timeouts.msrc_dss_tcc_us + MsrcOverhead)
        if enables.pre_range == 1:
            used_budget_us += (timeouts.pre_range_us + PreRangeOverhead)
        if enables.final_range == 1:
            used_budget_us += (timeouts.final_range_us + FinalRangeOverhead)

        measurement_timing_budget = used_budget_us

        if used_budget_us > budget_us:
            raise TimingBudgetError(f"Requested timeout is too large. It must be less than {budget_us}")

        final_range_timeout_us = budget_us - used_budget_us

        final_range_timeout_mclks = self.timeout_us_mclks(final_range_timeout_us, timeouts.final_range_period)
        if enables.pre_range == 1:
            final_range_timeout_mclks += timeouts.pre_range_mclks

        encoded = self.encode_timeout(final_range_timeout_mclks)
        write_byte_16(self.i2c_addr, FINAL_RANGE_CONFIG_TIMEOUT_MACROP_HI, encoded)


    def get_timing_budget(self):
        StartOverhead = 1910    # Startup delay in micro seconds?
        EndOverhead = 960   # End lag in micro seconds?
        MsrcOverhead = 660
        TccOverhead = 590
        DssOverhead = 690
        PreRangeOverhead = 660
        FinalRangeOverhead = 550

        # Budget in Micro Seconds
        budget_us = StartOverhead + EndOverhead

        sequence_config = self.get_sequence_config()
        enables = self.GetSequenceStepEnables(sequence_config)
        timeouts = self.GetSequenceStepTimeouts(self.i2c_addr, self, enables)

        if enables.tcc == 1:
            budget_us += (timeouts.msrc_dss_tcc_us + TccOverhead)
        if enables.dss == 1:
            budget_us += 2 * (timeouts.msrc_dss_tcc_us + DssOverhead)
        if enables.msrc == 1:
            budget_us += (timeouts.msrc_dss_tcc_us + MsrcOverhead)
        if enables.pre_range == 1:
            budget_us += (timeouts.pre_range_us + PreRangeOverhead)
        if enables.final_range == 1:
            budget_us += (timeouts.final_range_us + FinalRangeOverhead)

        measurement_timing_budget = budget_us
        return budget_us


    # Enables must be called first
    class GetSequenceStepEnables:
        def __init__(self, sequence_config):
            self.tcc = (sequence_config >> 4) & 0x1          # Target center check
            self.dss = (sequence_config >> 3) & 0x1          # Dynamic SPAD selection
            self.msrc = (sequence_config >> 2) & 0x1         # Minimum Signal Rate Check
            self.pre_range = (sequence_config >> 6) & 0x1    # Pre-range phase: Initial measurement using shorter period
            self.final_range = (sequence_config >> 7) & 0x1  # Final range phase: Longer vcsel period

    # Enables must be called first
    class GetSequenceStepTimeouts:
        def __init__(self, i2c_addr, parent_class, enables):

            self.pre_range_period = parent_class.get_vcsel_period(VcselPeriodPreRange)
            to_be_decoded = read_byte_16(i2c_addr, PRE_RANGE_CONFIG_TIMEOUT_MACROP_HI)
            self.pre_range_mclks = parent_class.decode_timeout( to_be_decoded )
            self.pre_range_us = parent_class.timeout_mclks_us(self.pre_range_mclks, self.pre_range_period)


            self.msrc_dss_tcc_mclks = read_byte_8(i2c_addr, MSRC_CONFIG_TIMEOUT_MACROP) + 1
            self.msrc_dss_tcc_us = parent_class.timeout_mclks_us(self.msrc_dss_tcc_mclks, self.pre_range_period)

            self.final_range_period = parent_class.get_vcsel_period(VcselPeriodFinalRange)
            to_be_decoded = read_byte_16(i2c_addr, FINAL_RANGE_CONFIG_TIMEOUT_MACROP_HI)
            self.final_range_mclks = parent_class.decode_timeout( to_be_decoded )


            if enables.pre_range == 1: # if the sensor is in the pre range state
                self.final_range_mclks -= self.pre_range_mclks # final range in macro clock cycles
                                                                # = itself - that of pre range macro clock cycles

            # final range period in micro seconds
            self.final_range_us = parent_class.timeout_mclks_us(self.final_range_mclks, self.final_range_period)


    def decode_timeout(self, value):
        return_var = ((value & 0x00FF) << ((value & 0xFF00) >> 8) + 1)
        return return_var

    def encode_timeout(self, timeout_mclks):
        ls_byte = 0 # Least significant byte
        ms_byte = 0 # Most significant byte

        if timeout_mclks > 0:
            ls_byte = timeout_mclks - 1

            while (ls_byte & 0xFFFFFF00) > 0:
                ls_byte >>= 1 # >>= is shifting a bit to the right and assigning it a value
                ms_byte += 1

            return (ms_byte << 8) | (ls_byte & 0xFF)

        else:
            raise EncodeError("Failed to encode!")


    # Continuous ranging mode makes the sensor continuously take range measurements
    # This starts that
    def start_continuous_ranging_mode(self, period_ms): # period_ms is how many milliseconds between shots

        write_byte_8(self.i2c_addr, 0x80, 0x01)
        write_byte_8(self.i2c_addr, 0xFF, 0x01)
        write_byte_8(self.i2c_addr, 0x00, 0x00)
        write_byte_8(self.i2c_addr, 0x91, self.stop_variable)
        write_byte_8(self.i2c_addr, 0x00, 0x01)
        write_byte_8(self.i2c_addr, 0xFF, 0x00)
        write_byte_8(self.i2c_addr, 0x80, 0x00)

        if period_ms != 0: # Sensor is in continuous mode?
            osc_calibrate_val = read_byte_16(self.i2c_addr, OSC_CALIBRATE_VAL)

            if osc_calibrate_val != 0:
                write_byte_32(self.i2c_addr, SYSTEM_INTERMEASUREMENT_PERIOD, period_ms)

        write_byte_8(self.i2c_addr, SYSRANGE_START, 0x04)

    def stop_continuous(self):
        write_byte_8(self.i2c_addr, SYSRANGE_START, 0x01) # Set it to single shot mode which isn't used here
        write_byte_8(self.i2c_addr, 0xFF, 0x01)
        write_byte_8(self.i2c_addr, 0x00, 0x00)
        write_byte_8(self.i2c_addr, 0x91, 0x00)
        write_byte_8(self.i2c_addr, 0x00, 0x01)
        write_byte_8(self.i2c_addr, 0xFF, 0x00)

    # Reads range from continuous mode
    # Returns result in mm
    # Fault tolerant
    def read_range_continuous_mm(self):
        start_time = time.perf_counter()
        while (read_byte_8(self.i2c_addr, RESULT_INTERRUPT_STATUS) & 0x07) == 0:
            end_time = time.perf_counter()
            elapsed_time = end_time - start_time
            if elapsed_time > self.io_timeout:
                raise ReadRuntimeError("Timeout Occured: Could not read data in time.\n"
                "Try Checking wires or increasing io_timeout")

        red_range = read_byte_16(self.i2c_addr, RESULT_RANGE_MM)
        return red_range


    # Converts time out form MCLKS (Macro Clock Cycles) to microseconds
    def timeout_mclks_us(self, timeout_period_m, vcsel_period_p):
        macro_period_ns = calc_macro_period(vcsel_period_p)
        to_mclks = timeout_period_m

        return ((to_mclks * macro_period_ns) + 500) / 1000

    def timeout_us_mclks(self, timeout_period_us, vscel_period_p):
        macro_period_ns = calc_macro_period(vscel_period_p)

        return ((timeout_period_us * 1000) + (macro_period_ns / 2)) / macro_period_ns

    # Checks if the timeout is long enough to allow for travel from computer to sensor
    def perform_single_reference_calibration(self, vhv_init_byte):  #?#
        write_byte_8(self.i2c_addr, SYSRANGE_START, 0x01 | vhv_init_byte)
        start_timeout = time.perf_counter()
        while (read_byte_8(self.i2c_addr, RESULT_INTERRUPT_STATUS) & 0x07) == 0:
            end_timeout = time.perf_counter()
            elapsed_time = end_timeout - start_timeout
            if elapsed_time > self.io_timeout / 1000: # convert timeout to milliseconds
                return False

        write_byte_8(self.i2c_addr, SYSTEM_INTERRUPT_CLEAR, 0x01)
        write_byte_8(self.i2c_addr, SYSRANGE_START, 0x00)

        return True


def push_addr_updates(sensor_list, xshut_list):
    for pin in xshut_list:
        GPIO.output(pin, GPIO.LOW)

    for sensor in sensor_list:
        GPIO.pin(sensor.xshut, GPIO.HIGH)
        sensor.update_address()
        





