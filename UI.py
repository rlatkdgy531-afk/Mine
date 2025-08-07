from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTextEdit, QGroupBox, QGridLayout, QApplication
)
from cal import calculate_drop_position  # 실제 계산 모듈

class RobotOffsetUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("로봇 좌표 계산기")
        self.setGeometry(300, 200, 700, 600)

        self.offset_x = None
        self.offset_y = None
        self.drop_coords = {}

        main_layout = QVBoxLayout()
        main_layout.setSpacing(10)

        # Offset 입력
        offset_group = QGroupBox("Offset 입력")
        offset_layout = QHBoxLayout()
        offset_layout.setSpacing(8)

        self.offset_x_input = QLineEdit()
        self.offset_y_input = QLineEdit()
        self.offset_x_input.setFixedWidth(80)
        self.offset_y_input.setFixedWidth(80)
        offset_btn = QPushButton("입력")
        offset_btn.clicked.connect(self.set_offset)

        offset_layout.addWidget(QLabel("X:"))
        offset_layout.addWidget(self.offset_x_input)
        offset_layout.addSpacing(20)  # X와 Y 사이 간격
        offset_layout.addWidget(QLabel("Y:"))
        offset_layout.addWidget(self.offset_y_input)
        offset_layout.addWidget(offset_btn)

        offset_group.setLayout(offset_layout)
        main_layout.addWidget(offset_group)

        self.offset_display_label = QLabel("현재 Offset 값: X=?, Y=?")
        main_layout.addWidget(self.offset_display_label)

        # Drop 입력
        drop_group = QGroupBox("Drop 좌표 입력")
        drop_layout = QGridLayout()
        drop_layout.setHorizontalSpacing(10)
        drop_layout.setVerticalSpacing(5)

        self.drop_inputs = {}
        for i in range(1, 5):
            x_input = QLineEdit()
            y_input = QLineEdit()
            x_input.setFixedWidth(80)
            y_input.setFixedWidth(80)
            input_btn = QPushButton("입력")
            input_btn.clicked.connect(lambda _, n=i, x=x_input, y=y_input: self.set_drop(n, x, y))

            drop_layout.addWidget(QLabel(f"Drop{i} X:"), i - 1, 0)
            drop_layout.addWidget(x_input, i - 1, 1)
            drop_layout.setHorizontalSpacing(10)  # 좌우 간격 조절
            drop_layout.setVerticalSpacing(4)     # 위아래 간격 조절

            drop_layout.addWidget(QLabel("Y:"), i - 1, 2)
            drop_layout.addWidget(y_input, i - 1, 3)
            drop_layout.addWidget(input_btn, i - 1, 4)

            self.drop_inputs[i] = (x_input, y_input)

        drop_group.setLayout(drop_layout)
        main_layout.addWidget(drop_group)

        self.drop_display_label = QLabel("입력된 Drop 좌표 없음")
        main_layout.addWidget(self.drop_display_label)

        # 계산 버튼
        calc_btn = QPushButton("계산하기")
        calc_btn.clicked.connect(self.calculate)
        main_layout.addWidget(calc_btn)

        # 초기화 버튼들
        reset_layout = QHBoxLayout()
        reset_layout.setSpacing(15)

        full_reset_btn = QPushButton("전체 초기화")
        offset_reset_btn = QPushButton("Offset 초기화")
        drop_reset_btn = QPushButton("Drop 초기화")

        full_reset_btn.clicked.connect(self.reset_all)
        offset_reset_btn.clicked.connect(self.reset_offset)
        drop_reset_btn.clicked.connect(self.reset_drop)

        reset_layout.addWidget(full_reset_btn)
        reset_layout.addWidget(offset_reset_btn)
        reset_layout.addWidget(drop_reset_btn)

        main_layout.addLayout(reset_layout)

        # 출력 결과창
        self.result_box = QTextEdit()
        self.result_box.setReadOnly(True)
        main_layout.addWidget(self.result_box)

        self.setLayout(main_layout)

    def set_offset(self):
        try:
            self.offset_x = float(self.offset_x_input.text())
            self.offset_y = float(self.offset_y_input.text())
            self.offset_display_label.setText(f"현재 Offset 값: X={self.offset_x}, Y={self.offset_y}")
            self.append_result(f"[Offset 입력 완료] X={self.offset_x}, Y={self.offset_y}")
        except ValueError:
            self.append_result("Offset 입력 오류: 숫자를 입력하세요.")

    def set_drop(self, drop_num, x_input, y_input):
        try:
            x = float(x_input.text())
            y = float(y_input.text())
            self.drop_coords[drop_num] = (x, y)
            self.update_drop_label()
            self.append_result(f"[Drop{drop_num} 입력 완료] X={x}, Y={y}")
        except ValueError:
            self.append_result(f"Drop{drop_num} 입력 오류: 숫자를 입력하세요.")

    def update_drop_label(self):
        if not self.drop_coords:
            self.drop_display_label.setText("입력된 Drop 좌표 없음")
            return
        text = "현재 입력된 Drop 좌표:\n"
        for k, (x, y) in self.drop_coords.items():
            text += f"  Drop{k}: X={x}, Y={y}\n"
        self.drop_display_label.setText(text.strip())

    def calculate(self):
        if self.offset_x is None or self.offset_y is None:
            self.append_result("Offset 값을 먼저 입력하세요.")
            return
        if not self.drop_coords:
            self.append_result("Drop 좌표를 입력하세요.")
            return

        self.append_result("[계산 결과]")
        for i, (x, y) in self.drop_coords.items():
            cx, cy = calculate_drop_position(x, y, self.offset_x, self.offset_y)
            self.append_result(f"  Drop{i} → 계산된 좌표: X={cx:.2f}, Y={cy:.2f}")
        self.append_result("")

    def reset_all(self):
        self.offset_x = self.offset_y = None
        self.drop_coords.clear()
        self.offset_x_input.clear()
        self.offset_y_input.clear()
        for x_input, y_input in self.drop_inputs.values():
            x_input.clear()
            y_input.clear()
        self.offset_display_label.setText("현재 Offset 값: X=?, Y=?")
        self.drop_display_label.setText("입력된 Drop 좌표 없음")
        self.result_box.clear()

    def reset_offset(self):
        self.offset_x = self.offset_y = None
        self.offset_x_input.clear()
        self.offset_y_input.clear()
        self.offset_display_label.setText("현재 Offset 값: X=?, Y=?")
        self.append_result("[Offset 초기화 완료]")

    def reset_drop(self):
        self.drop_coords.clear()
        for x_input, y_input in self.drop_inputs.values():
            x_input.clear()
            y_input.clear()
        self.drop_display_label.setText("입력된 Drop 좌표 없음")
        self.append_result("[Drop 좌표 초기화 완료]")

    def append_result(self, text):
        self.result_box.append(text)

# 실행 테스트 (main.py 파일에서는 아래 부분 사용)
if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    window = RobotOffsetUI()
    window.show()
    sys.exit(app.exec_())
