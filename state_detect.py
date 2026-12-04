from adafruit_circuitplayground.express import cpx
import time
import random

class Status:
    IDLE = 1

    # light sensor
    FALL_ASLEEP = 2
    WAKES_UP = 3

    # temperature sensor
    SWEAT = 7
    SHIVER = 8

    # color sensor (TBD)
    FEED_WITH_COLOR = 9

    # accelerometer
    DIZZY = 10
    LOOK_AT_YOU = 11

    # touch-pad 
    HAPPY = 12 

class readyState:
    # transition state
    LIGHT_READY = 13
    TEMP_READY = 14
    SHAKE_READY = 15
    TAP_READY = 16 # tapped & patting

class PET:
    def __init__(self):
        self.state = Status.IDLE
        self.ready_states = []
        self.light = 120 #TODO: need default value
        self.temperature = 24 #TODO: need default value (in celcius)
        self.isShaking = False
        self.tapped = False
        self.patting = False

        self.tap_log = []
        #TODO: add more state(hunger, happiness, tireness)
    
    # util function
    def get_measurement_mean(self, value, n=20):
        total = 0
        for i in range(n):
            total += value()
            time.sleep(0.05)
        
        return total / n # get the mean value
    
    # methods to get raw sensor values
    def get_light_sensor(self):
        # start_time = time.monotonic()
        # duration = 1 # sec

        # values = []
        # while time.monotonic - start_time <= duration:
        #     values.append(cpx.light)
        # self.light = sum(values) / len(values) # get the mean value
        self.light = self.get_measurement_mean(lambda: cpx.light)

    def get_temp_sensor(self):
        self.temperature = self.get_measurement_mean(lambda: cpx.temperature)

    def get_shaked(self):
        self.isShaking = cpx.shake()

    # def get_tapped(self):
    #     self.tapped = cpx.tapped

    # def get_patting(self, tap_times=2, window=3): # TODO: change the default number
    #     start_time = time.monotonic()

    #     if self.tapped:
    #         self.tap_log.append(start_time)

    #     self.tap_log = [x for x in self.tap_log if (start_time - x < window)]

    #     if len(self.tap_log) >= tap_times:
    #         self.patting = True
    #     else:
    #         self.patting = False
    def get_tapped(self):
        self.tapped = len(cpx.touched) == 1

    def get_patting(self):
        self.patting = len(cpx.touched) > 1

    # functions to pick out specific state TODO: tune the numbers
    def isFallAsleep(self):
        return self.light < 7
    def isWakesUp(self):
        return self.light > 180
    def isSweat(self):
        return self.temperature > 27
    def isShiver(self):
        return self.temperature < 20
    def isDizzy(self):
        return self.isShaking
    def isLooking(self):
        return self.tapped
    def isHappy(self):
        return self.patting
    
    # state transition function
    def get_state(self):
        self.get_light_sensor()
        self.get_temp_sensor()
        self.get_shaked()
        self.get_tapped()
        self.get_patting()
    
    def update_transition_state(self):
        # update transition state list
        ## light_ready
        if (self.isFallAsleep() or self.isWakesUp()):
            if readyState.LIGHT_READY not in self.ready_states:
                self.ready_states.append(readyState.LIGHT_READY)
        else:
            if readyState.LIGHT_READY in self.ready_states:
                self.ready_states.remove(readyState.LIGHT_READY)
        ## temp_ready
        if (self.isShiver() or self.isSweat()):
            if readyState.TEMP_READY not in self.ready_states:
                self.ready_states.append(readyState.TEMP_READY)
        else:
            if readyState.TEMP_READY in self.ready_states:
                self.ready_states.remove(readyState.TEMP_READY)
        # shake_ready
        if (self.isDizzy()):
            if readyState.SHAKE_READY not in self.ready_states:
                self.ready_states.append(readyState.SHAKE_READY)
        else:
            if readyState.SHAKE_READY in self.ready_states:
                self.ready_states.remove(readyState.SHAKE_READY)
        # tap_ready
        if (self.isLooking() or self.isHappy()):
            if readyState.TAP_READY not in self.ready_states:
                self.ready_states.append(readyState.TAP_READY)
        else:
            if readyState.TAP_READY in self.ready_states:
                self.ready_states.remove(readyState.TAP_READY)

    def map_readyState_state(self, rs):
        if rs == readyState.LIGHT_READY:
            if self.isFallAsleep():
                self.state = Status.FALL_ASLEEP
            elif self.isWakesUp():
                self.state = Status.WAKES_UP
        elif rs == readyState.TEMP_READY:
            if self.isSweat():
                self.state = Status.SWEAT
            elif self.isShiver():
                self.state = Status.SHIVER
        elif rs == readyState.SHAKE_READY:
            self.state = Status.DIZZY
        elif rs == readyState.TAP_READY:
            if self.isLooking():
                self.state = Status.LOOK_AT_YOU
            elif self.isHappy():
                self.state = Status.HAPPY

    def update_state(self):
        self.update_transition_state()
        if len(self.ready_states) > 1:
            newState = random.choice(self.ready_states)
            self.map_readyState_state(newState)
        elif len(self.ready_states) == 1:
            newState = self.ready_states[0]
            self.map_readyState_state(newState)
        else:  #empty list
            self.state = Status.IDLE

    