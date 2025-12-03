from controller.resep_controller import ResepController
from gui.app_gui import ResepAppGUI


def main():
    controller = ResepController(path_excel="resep_ayam_fix.xlsx")
    app = ResepAppGUI(controller)
    app.run()


if __name__ == "__main__":
    main()
