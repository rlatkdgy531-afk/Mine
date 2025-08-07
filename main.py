import sys
from PyQt5.QtWidgets import QApplication
from UI import RobotOffsetUI

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RobotOffsetUI()
    window.show()
    sys.exit(app.exec())
 