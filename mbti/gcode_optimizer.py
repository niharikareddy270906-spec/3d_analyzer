def optimize_gcode(input_path, output_path, defects):
    with open(input_path, "r") as f:
        lines = f.readlines()

    optimized = []

    for line in lines:
        if "hole_detected" in defects and "E" in line:
            line = line.strip() + " ; extrusion increased\n"

        if "extra_material" in defects and "E" in line:
            line = line.replace("E", "E-")

        optimized.append(line)

    with open(output_path, "w") as f:
        f.writelines(optimized)
