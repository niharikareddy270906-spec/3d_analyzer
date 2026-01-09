from defect_detection import detect_defects
from gcode_optimizer import optimize_gcode

IMAGE_PATH = "inputs/printed.jpg"
GCODE_INPUT = "inputs/input.gcode"
GCODE_OUTPUT = "outputs/optimized.gcode"

def run_module():
    defects = detect_defects(IMAGE_PATH)
    print("Detected defects:", defects)

    optimize_gcode(GCODE_INPUT, GCODE_OUTPUT, defects)

    print("Optimized G-code saved at:", GCODE_OUTPUT)

if __name__ == "__main__":
    run_module()
