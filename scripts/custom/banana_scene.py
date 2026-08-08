import argparse

from isaaclab.app import AppLauncher

# ---------------------------------------------------------
# Launch Isaac Lab / Isaac Sim
# ---------------------------------------------------------

parser = argparse.ArgumentParser()
AppLauncher.add_app_launcher_args(parser)
args_cli = parser.parse_args()

app_launcher = AppLauncher(args_cli)
simulation_app = app_launcher.app

# Imports that require Isaac Sim to already be running
import omni.usd


# ---------------------------------------------------------
# Open the robot + banana + bowl stage
# ---------------------------------------------------------

USD_PATH = (
    "https://omniverse-content-production.s3-us-west-2.amazonaws.com/"
    "Assets/Isaac/6.0/Isaac/IsaacLab/Arena/assets/robot_library/"
    "droid/franka_robotiq_2f_85_flattened.usd"
)

print("[INFO] Loading robot + banana + bowl scene...")

omni.usd.get_context().open_stage(USD_PATH)

print("[INFO] Scene loaded.")


# ---------------------------------------------------------
# Keep application running
# ---------------------------------------------------------

while simulation_app.is_running():
    simulation_app.update()

simulation_app.close()