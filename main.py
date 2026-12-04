from adafruit_circuitplayground.express import cpx
import state_detect
import time

pet = state_detect.PET()
def setup():
    # TODO: put all initialization code here
    cpx.detect_taps = 1
    pass

def loop():
    while True:
        # if button a/b is pressed, exit the loop
        if cpx.button_a or cpx.button_b:
            break

        # get newest value from sensors and update state
        pet.get_state()
        pet.update_state()

        # debug code:
        print(f"Current State: {pet.state}")
        time.sleep(0.5)

def main():
    setup()
    loop()

if __name__ == '__main__':
    main()