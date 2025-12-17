from datetime import datetime

from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont, QIcon, QColor, QPainter, QIntValidator, QBrush
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QPushButton,
    QHBoxLayout, QVBoxLayout, QStackedWidget, QFrame,
    QLabel, QGraphicsDropShadowEffect, QGroupBox, QMessageBox,
    QLineEdit, QComboBox, QFormLayout, QDialog,
    QTableWidget, QTableWidgetItem, QHeaderView, QCheckBox, QScrollArea, QTextEdit
)
from PyQt6.QtCharts import QChart, QChartView, QPieSeries, QPieSlice

COLORS = {
    'primary': '#E53078',
    'primary_hover': '#EB5692',
    'accent': '#3E5FC2',
    'accent_hover': '#4C6BC8',
    'success': '#27AE60',
    'success_hover': '#2ECC71',
    'warning': '#F39C12',
    'danger': '#962828',
    'danger_hover': '#DA4B4B',
    'light': '#FAFAFE',
    'dark': '#4F4F4F',
    'gray': '#95A5A6',
}

STYLES = {
    'nav_button': f"""
        QPushButton {{
            height: 120px;
            background-color: {COLORS['primary']};
            color: {COLORS['light']};
            border: 4px solid {COLORS['light']};
            padding: 0 20px;
            font-size: 18pt;
            font-weight: bold;
            margin-bottom: -16px;
            border-radius: 18px;
        }}
        QPushButton:checked {{
            background-color: {COLORS['light']};
            color: {COLORS['primary']};
            border-bottom: 7px solid transparent;
        }}
        QPushButton:hover {{ background-color: {COLORS['primary_hover']}; }}
        QPushButton:checked:hover {{ background-color: {COLORS['light']}; }}
    """,

    'logout_button': f"""
        QPushButton {{
            background-color: {COLORS['danger']};
            color: white;
            border: none;
            border-radius: 14px;
            padding: 8px 16px;
            font-size: 18pt;
            height: 96px;
            font-weight: bold;
            margin-bottom: -10px;
        }}
        QPushButton:hover {{ background-color: {COLORS['danger_hover']}; }}
    """
}


class CSSKodigo:
    @staticmethod
    def button(text, type='primary', size='normal', parent=None):
        btn = QPushButton(text, parent)
        padding = '4px 10px' if size == 'small' else '8px 16px' if size == 'normal' else '10px 20px'

        color_map = {
            'primary': (COLORS['primary'], COLORS['primary_hover'], 'white'),
            'accent': (COLORS['accent'], COLORS['accent_hover'], 'white'),
            'success': (COLORS['success'], COLORS['success_hover'], 'white'),
            'warning': (COLORS['warning'], COLORS['warning'], 'white'),
            'cancel': (COLORS['gray'], COLORS['gray'], 'white'),
        }

        bg, hover, fg = color_map.get(type, color_map['primary'])
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {bg};
                color: {fg};
                border: 1px solid {bg};
                padding: {padding};
                border-radius: 4px;
                font-weight: bold;
            }}
            QPushButton:hover {{ background-color: {hover}; }}
        """)
        return btn


class InfoCard(QWidget):
    def __init__(self, title, value, color=COLORS['accent']):
        super().__init__()
        self.setStyleSheet("background-color: transparent;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)

        container = QFrame()
        container.setStyleSheet(f"""
            background-color: {COLORS['light']};
            border-radius: 18px;
            border: 2px solid {COLORS['light']};
        """)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setOffset(2, 2)
        shadow.setColor(QColor(0, 0, 0, 50))
        container.setGraphicsEffect(shadow)

        content = QVBoxLayout(container)
        content.setContentsMargins(20, 20, 20, 20)
        content.setSpacing(10)

        title_lbl = QLabel(title)
        title_lbl.setFont(QFont("harmonyos sans sc", 14, QFont.Weight.Medium))
        title_lbl.setStyleSheet(f"color: {COLORS['dark']};")

        self.value_lbl = QLabel(str(value))
        self.value_lbl.setFont(QFont("ocr a", 36, QFont.Weight.Bold))
        self.value_lbl.setStyleSheet(f"color: {color};")

        content.addWidget(title_lbl)
        content.addWidget(self.value_lbl)
        content.addStretch()

        layout.addWidget(container)

    def update_value(self, value):
        self.value_lbl.setText(str(value))


class AdminMainWindow(QMainWindow):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setup_window()
        self.init_ui()
        self.refresh_dashboard()

    def styled_message_box(self, icon_type='information', title='', text='', buttons=QMessageBox.StandardButton.Ok):
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle(title)
        msg_box.setText(text)

        msg_box.setStyleSheet(f"""
            QMessageBox {{
                background-color: {COLORS['light']};
            }}
            QMessageBox QLabel {{
                color: {COLORS['dark']};
            }}
            QMessageBox QPushButton {{
                background-color: {COLORS['primary']};
                color: white;
                border: 1px solid {COLORS['primary']};
                border-radius: 4px;
                padding: 5px 15px;
                font-weight: bold;
            }}
            QMessageBox QPushButton:hover {{
                background-color: {COLORS['primary_hover']};
                border: 1px solid {COLORS['primary_hover']};
            }}
        """)

        if icon_type == 'information':
            msg_box.setIcon(QMessageBox.Icon.Information)
        elif icon_type == 'warning':
            msg_box.setIcon(QMessageBox.Icon.Warning)
        elif icon_type == 'critical':
            msg_box.setIcon(QMessageBox.Icon.Critical)
        elif icon_type == 'question':
            msg_box.setIcon(QMessageBox.Icon.Question)

        msg_box.setStandardButtons(buttons)

        return msg_box

    def setup_window(self):
        self.setWindowTitle("Apruvet ADMIN")
        self.setFixedSize(1150, 650)
        screen = QApplication.primaryScreen().geometry()
        self.move((screen.width() - 1150) // 2, (screen.height() - 650) // 2)
        self.setWindowIcon(QIcon("./Images/windowicon.png"))

    def init_ui(self):
        central = QWidget()
        central.setStyleSheet(f"background-color: {COLORS['primary']};")
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 32, 0, 0)
        main_layout.setSpacing(0)

        nav_frame = self.create_navigation()

        self.stack = QStackedWidget()
        self.stack.setStyleSheet(f"background-color: {COLORS['light']}; color: {COLORS['primary']};")

        self.page_dashboard = self.create_dashboard_page()
        self.page_staff = self.create_staff_management_page()
        self.page_history = self.create_history_page()

        self.stack.addWidget(self.page_dashboard)
        self.stack.addWidget(self.page_staff)
        self.stack.addWidget(self.page_history)

        main_layout.addWidget(nav_frame)
        main_layout.addWidget(self.stack)

    def create_navigation(self):
        nav = QFrame()
        nav.setMaximumHeight(80)

        layout = QHBoxLayout(nav)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(8)

        labels = ["DASHBOARD", "STAFF MANAGEMENT", "HISTORY", "Log Out"]
        self.buttons = []

        for i, text in enumerate(labels):
            btn = QPushButton(text)
            btn.setFont(QFont("harmonyos sans sc", 18))

            if text == "Log Out":
                btn.setStyleSheet(STYLES['logout_button'])
                btn.clicked.connect(self.handle_logout)
            else:
                btn.setCheckable(True)
                btn.setAutoExclusive(True)
                btn.setStyleSheet(STYLES['nav_button'])
                btn.clicked.connect(lambda checked, idx=i: self.handle_nav(idx))

            if i == 0:
                btn.setChecked(True)

            self.buttons.append(btn)
            layout.addWidget(btn)

        return nav

    def handle_nav(self, idx):
        self.stack.setCurrentIndex(idx)
        if idx == 0:
            self.refresh_dashboard()
        elif idx == 1:
            self.refresh_staff_table()
        elif idx == 2:
            self.refresh_history_table()

    def handle_logout(self):
        try:
            msg_box = QMessageBox(self)
            msg_box.setWindowTitle('Logout Confirmation')
            msg_box.setText('Are you sure you want to logout?')

            msg_box.setStyleSheet(f"""
                QMessageBox {{
                    background-color: {COLORS['primary']};
                    color: white;
                }}
                QMessageBox QLabel {{
                    color: white;
                    font-size: 12px;
                }}
                QMessageBox QPushButton {{
                    background-color: {COLORS['accent']};
                    color: white;
                    border: 1px solid white;
                    border-radius: 4px;
                    padding: 6px 15px;
                    font-weight: bold;
                }}
                QMessageBox QPushButton:hover {{
                    background-color: {COLORS['accent_hover']};
                }}
            """)

            msg_box.setIcon(QMessageBox.Icon.Question)
            msg_box.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            msg_box.setDefaultButton(QMessageBox.StandardButton.No)

            result = msg_box.exec()

            if result == QMessageBox.StandardButton.Yes:
                self.controller.handle_logout(self)

        except Exception as e:
            print(f"Error during logout: {e}")
            self.styled_message_box(
                icon_type='critical',
                title='Error',
                text=f'An error occurred: {str(e)}'
            ).exec()

    def create_dashboard_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        header_layout = QHBoxLayout()

        title = QLabel("  Admin Dashboard")
        title.setFont(QFont("harmonyos sans sc", 24, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {COLORS['dark']};")
        header_layout.addWidget(title)

        header_layout.addStretch()

        report_btn = CSSKodigo.button(" Monthly Report", 'accent', 'normal')
        report_btn.clicked.connect(self.open_report_dialog)
        header_layout.addWidget(report_btn)

        refresh_btn = CSSKodigo.button("Refresh", 'success', 'normal')
        refresh_btn.setIcon(QIcon("./Images/refresh.png"))
        refresh_btn.setIconSize(QSize(16, 16))
        refresh_btn.clicked.connect(self.refresh_dashboard)
        header_layout.addWidget(refresh_btn)

        layout.addLayout(header_layout)

        kpi_layout = QHBoxLayout()
        kpi_layout.setSpacing(20)

        self.kpi_today = InfoCard("Today's Appointments", "0", COLORS['primary'])
        self.kpi_total = InfoCard("Total Appointments", "0", COLORS['accent'])
        self.kpi_pending = InfoCard("Pending Requests", "0", COLORS['warning'])
        self.kpi_overall_success = InfoCard("Overall Show-up Rate", "0%", COLORS['success'])

        kpi_layout.addWidget(self.kpi_today)
        kpi_layout.addWidget(self.kpi_total)
        kpi_layout.addWidget(self.kpi_pending)
        kpi_layout.addWidget(self.kpi_overall_success)

        layout.addLayout(kpi_layout)

        charts_layout = QHBoxLayout()
        charts_layout.setSpacing(20)

        chart_container_left = QGroupBox("Appointment Status (Last 30 Days)")
        chart_container_left.setStyleSheet(f"""
            QGroupBox {{
                font-weight: bold;
                font-size: 14px;
                color: {COLORS['dark']};
                border: 2px solid {COLORS['light']};
                border-radius: 10px;
                margin-top: 10px;
                min-width: 350px;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }}
        """)
        chart_left_layout = QVBoxLayout(chart_container_left)

        self.status_chart_view = QChartView()
        self.status_chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.status_chart_view.setMinimumHeight(300)
        chart_left_layout.addWidget(self.status_chart_view)

        charts_layout.addWidget(chart_container_left)

        chart_container_right = QGroupBox("Top Clinicians This Month")
        chart_container_right.setStyleSheet(f"""
            QGroupBox {{
                font-weight: bold;
                font-size: 14px;
                color: {COLORS['dark']};
                border: 2px solid {COLORS['light']};
                border-radius: 10px;
                margin-top: 10px;
                min-width: 350px;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }}
        """)
        chart_right_layout = QVBoxLayout(chart_container_right)

        self.top_clinicians_container = QWidget()
        self.top_clinicians_layout = QVBoxLayout(self.top_clinicians_container)
        self.top_clinicians_layout.setSpacing(5)
        self.top_clinicians_layout.setContentsMargins(0, 0, 0, 0)

        placeholder = QLabel("Loading clinicians data...")
        placeholder.setStyleSheet(f"color: {COLORS['gray']}; font-style: italic;")
        self.top_clinicians_layout.addWidget(placeholder)

        chart_right_layout.addWidget(self.top_clinicians_container)
        chart_right_layout.addStretch()

        charts_layout.addWidget(chart_container_right)

        layout.addLayout(charts_layout, stretch=1)

        return page

    def refresh_dashboard(self):
        try:
            dashboard_data = self.controller.get_dashboard_data()
            kpis = dashboard_data.get('kpis', {})

            self.kpi_today.update_value(kpis.get('today_appointments', 0))
            self.kpi_total.update_value(kpis.get('total_appointments', 0))
            self.kpi_pending.update_value(kpis.get('pending_requests', 0))
            self.kpi_overall_success.update_value(f"{kpis.get('overall_success_rate', 0)}%")

            self.update_status_pie_chart(dashboard_data.get('status_stats', []))
            self.update_top_clinicians(dashboard_data.get('top_clinicians', []))

        except Exception as e:
            print(f"Error refreshing dashboard: {e}")
            error_label = QLabel(f"Error loading data: {str(e)}")
            error_label.setStyleSheet(f"color: {COLORS['danger']};")

            while self.top_clinicians_layout.count():
                item = self.top_clinicians_layout.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()
            self.top_clinicians_layout.addWidget(error_label)

    def update_status_pie_chart(self, status_stats):
        try:
            chart = QChart()
            chart.legend().setVisible(True)
            chart.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
            chart.setBackgroundVisible(False)

            series = QPieSeries()

            color_map = {
                'success': COLORS['success'],
                'danger': COLORS['danger'],
                'warning': COLORS['warning'],
                'primary': COLORS['primary'],
                'accent': COLORS['accent'],
                'gray': COLORS['gray']
            }

            if status_stats:
                for stat in status_stats:
                    label = stat.get('label', 'Unknown')
                    count = stat.get('count', 0)
                    percentage = stat.get('percentage', 0)
                    color_key = stat.get('color', 'gray')

                    if count > 0:
                        slice = QPieSlice(f"{label} ({percentage}%)", count)
                        slice.setColor(QColor(color_map.get(color_key, COLORS['gray'])))
                        slice.setLabelVisible(True)
                        slice.setLabelPosition(QPieSlice.LabelPosition.LabelOutside)
                        slice.setLabelArmLengthFactor(0.1)
                        slice.setLabelBrush(QBrush(QColor(COLORS['dark'])))

                        series.append(slice)

                if series.count() == 0:
                    slice = QPieSlice("No Data Available", 1)
                    slice.setColor(QColor(COLORS['gray']))
                    slice.setLabelVisible(True)
                    series.append(slice)
            else:
                slice = QPieSlice("No Data Available", 1)
                slice.setColor(QColor(COLORS['gray']))
                slice.setLabelVisible(True)
                series.append(slice)

            chart.addSeries(series)
            self.status_chart_view.setChart(chart)

        except Exception as e:
            print(e)

    def update_top_clinicians(self, clinicians):
        try:
            while self.top_clinicians_layout.count():
                item = self.top_clinicians_layout.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()

            if not clinicians:
                no_data = QLabel("No clinician data available")
                no_data.setStyleSheet(f"color: {COLORS['gray']}; font-style: italic;")
                self.top_clinicians_layout.addWidget(no_data)
                return

            header_widget = QWidget()
            header_layout = QHBoxLayout(header_widget)
            header_layout.setContentsMargins(5, 5, 5, 10)
            header_layout.setSpacing(10)

            rank_header = QLabel("#")
            rank_header.setFont(QFont("harmonyos sans sc", 10, QFont.Weight.Bold))
            rank_header.setStyleSheet(f"color: {COLORS['primary']}; min-width: 30px;")
            header_layout.addWidget(rank_header)

            name_header = QLabel("Clinician")
            name_header.setFont(QFont("harmonyos sans sc", 10, QFont.Weight.Bold))
            name_header.setStyleSheet(f"color: {COLORS['dark']};")
            header_layout.addWidget(name_header, stretch=1)

            appointments_header = QLabel("Apps")

            appointments_header.setFont(QFont("harmonyos sans sc", 10, QFont.Weight.Bold))
            appointments_header.setStyleSheet(f"color: {COLORS['success']}; min-width: 50px;")
            header_layout.addWidget(appointments_header)

            success_header = QLabel("Show-Up %")
            success_header.setFont(QFont("harmonyos sans sc", 10, QFont.Weight.Bold))
            success_header.setStyleSheet(f"color: {COLORS['accent']}; min-width: 60px;")
            header_layout.addWidget(success_header)

            self.top_clinicians_layout.addWidget(header_widget)

            separator = QFrame()
            separator.setFrameShape(QFrame.Shape.HLine)
            separator.setFrameShadow(QFrame.Shadow.Sunken)
            separator.setStyleSheet(f"background-color: {COLORS['gray']}; height: 1px;")
            self.top_clinicians_layout.addWidget(separator)

            for i, clinician in enumerate(clinicians, 1):
                row_widget = QWidget()
                row_layout = QHBoxLayout(row_widget)
                row_layout.setContentsMargins(5, 8, 5, 8)
                row_layout.setSpacing(10)

                rank_label = QLabel(f"{i}.")
                rank_label.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Bold))
                rank_label.setStyleSheet(f"color: {COLORS['primary']}; min-width: 30px;")
                row_layout.addWidget(rank_label)

                name_spec = QLabel(f"{clinician.get('name', 'N/A')}")
                name_spec.setFont(QFont("harmonyos sans sc", 10, QFont.Weight.Medium))
                name_spec.setStyleSheet(f"color: {COLORS['dark']};")
                row_layout.addWidget(name_spec, stretch=1)

                count = clinician.get('appointment_count', 0) or 0
                count_label = QLabel(f"{count}")
                count_label.setFont(QFont("harmonyos sans sc", 10, QFont.Weight.Bold))
                count_label.setStyleSheet(f"color: {COLORS['success']}; min-width: 50px;")
                count_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                row_layout.addWidget(count_label)

                success_rate = clinician.get('success_rate', 0) or 0
                success_label = QLabel(f"{success_rate}%")
                success_label.setFont(QFont("harmonyos sans sc", 10, QFont.Weight.Bold))
                success_label.setStyleSheet(f"color: {COLORS['accent']}; min-width: 60px;")
                success_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                row_layout.addWidget(success_label)

                self.top_clinicians_layout.addWidget(row_widget)

        except Exception as e:
            print(e)

    def create_staff_management_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        header_layout = QHBoxLayout()
        title = QLabel("Staff Account Management")
        title.setFont(QFont("harmonyos sans sc", 24, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {COLORS['dark']};")
        header_layout.addWidget(title)
        header_layout.addStretch()

        add_btn = CSSKodigo.button("+ Add Staff Account", 'accent', 'normal')
        add_btn.clicked.connect(self.open_add_staff_dialog)
        header_layout.addWidget(add_btn)

        refresh_btn = CSSKodigo.button("Refresh", 'success', 'normal')
        refresh_btn.setIcon(QIcon("./Images/refresh.png"))
        refresh_btn.setIconSize(QSize(16, 16))
        refresh_btn.clicked.connect(self.refresh_staff_table)
        header_layout.addWidget(refresh_btn)

        layout.addLayout(header_layout)

        self.staff_table = QTableWidget()
        self.staff_table.setStyleSheet(f"""
            QTableWidget {{
                background-color: {COLORS['light']};
                border: 2px solid {COLORS['light']};
                border-radius: 10px;
                gridline-color: {COLORS['gray']};
                font-size: 12px;
            }}
            QTableWidget::item {{
                padding: 10px;
            }}
            QTableWidget::item:selected {{
                background-color: {COLORS['primary']};
                color: white;
            }}
            QHeaderView::section {{
                background-color: {COLORS['primary']};
                color: white;
                padding: 12px;
                border: 1px solid {COLORS['primary']};
                font-weight: bold;
                font-size: 13px;
            }}
        """)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setOffset(2, 2)
        shadow.setColor(QColor(0, 0, 0, 30))
        self.staff_table.setGraphicsEffect(shadow)

        self.staff_table.setColumnCount(4)
        self.staff_table.setHorizontalHeaderLabels([
            "Staff Name", "Role", "Date Hired", "View/Edit"
        ])

        header = self.staff_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)

        self.staff_table.setColumnWidth(1, 120)
        self.staff_table.setColumnWidth(2, 120)
        self.staff_table.setColumnWidth(3, 150)

        self.staff_table.verticalHeader().setVisible(False)
        self.staff_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.staff_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)

        layout.addWidget(self.staff_table)

        return page

    def refresh_staff_table(self):
        try:
            staff_list = self.controller.get_all_staff()
            self.staff_table.setRowCount(0)

            if not staff_list:

                self.staff_table.setRowCount(1)
                self.staff_table.setRowHeight(0, 50)
                no_data_item = QTableWidgetItem("No staff accounts found")
                no_data_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                no_data_item.setForeground(QColor(COLORS['gray']))
                no_data_item.setFont(QFont("harmonyos sans sc", 11))
                self.staff_table.setItem(0, 0, no_data_item)
                self.staff_table.setSpan(0, 0, 1, 4)
                return

            for row, staff in enumerate(staff_list):
                self.staff_table.insertRow(row)
                self.staff_table.setRowHeight(row, 60)

                staff_id = staff.get('staff_ID', '')
                full_name = staff.get('full_name', '').strip()
                if not full_name:
                    full_name = f"{staff.get('FName', '')} {staff.get('LName', '')}".strip()

                role = staff.get('role', '').capitalize()
                is_active = staff.get('is_active', True)

                name_item = QTableWidgetItem(full_name)
                name_item.setFont(QFont("harmonyos sans sc", 11))
                if not is_active:
                    name_item.setForeground(QColor(COLORS['danger']))
                else:
                    name_item.setForeground(QColor(COLORS['dark']))

                self.staff_table.setItem(row, 0, name_item)

                role_item = QTableWidgetItem(role)
                role_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                role_item.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Medium))

                if role.lower() == 'clinician':
                    role_item.setForeground(QColor(COLORS['accent']))
                elif role.lower() == 'receptionist':
                    role_item.setForeground(QColor(COLORS['primary']))
                elif role.lower() == 'admin':
                    role_item.setForeground(QColor(COLORS['success']))

                if not is_active:
                    role_item.setForeground(QColor(COLORS['gray']))

                self.staff_table.setItem(row, 1, role_item)

                date_hired = staff.get('date_Hired', '')
                if date_hired:
                    if isinstance(date_hired, str):
                        date_str = date_hired
                    else:
                        date_str = date_hired.strftime('%Y-%m-%d')
                else:
                    date_str = 'N/A'

                date_item = QTableWidgetItem(date_str)
                date_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                date_item.setFont(QFont("harmonyos sans sc", 11))
                if not is_active:
                    date_item.setForeground(QColor(COLORS['danger']))
                else:
                    date_item.setForeground(QColor(COLORS['dark']))
                self.staff_table.setItem(row, 2, date_item)

                action_widget = QWidget()
                action_layout = QHBoxLayout(action_widget)
                action_layout.setContentsMargins(5, 5, 5, 5)
                action_layout.setSpacing(10)

                edit_btn = QPushButton("Edit")
                edit_btn.setFont(QFont("harmonyos sans sc", 10))
                edit_btn.setMinimumSize(35, 30)
                edit_btn.setStyleSheet(f"""
                    QPushButton {{
                        background-color: {COLORS['primary']};
                        color: white;
                        border: none;
                        border-radius: 5px;
                        padding: 8px 16px;
                        font-weight: bold;
                    }}
                    QPushButton:hover {{
                        background-color: {COLORS['primary_hover']};
                    }}
                """)
                edit_btn.clicked.connect(lambda checked, s_id=staff_id:
                                         self.open_edit_staff_dialog(s_id))
                action_layout.addWidget(edit_btn)

                action_layout.addStretch()
                self.staff_table.setCellWidget(row, 3, action_widget)
        except Exception as e:

            print(f"Error refreshing staff table: {e}")
            self.staff_table.setRowCount(1)
            self.staff_table.setRowHeight(0, 50)
            error_item = QTableWidgetItem(f"Error loading data: {str(e)}")
            error_item.setForeground(QColor(COLORS['danger']))
            error_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            error_item.setFont(QFont("harmonyos sans sc", 11))
            self.staff_table.setItem(0, 0, error_item)
            self.staff_table.setSpan(0, 0, 1, 4)

    def open_edit_staff_dialog(self, staff_id):
        dialog = EditStaffDialog(self, self.controller, staff_id)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.refresh_staff_table()

    def open_add_staff_dialog(self):
        dialog = AddStaffDialog(self, self.controller)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.refresh_staff_table()

    def create_history_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        header_layout = QHBoxLayout()

        title = QLabel("Transaction History")
        title.setFont(QFont("harmonyos sans sc", 24, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {COLORS['dark']};")
        header_layout.addWidget(title)

        header_layout.addStretch()

        refresh_btn = CSSKodigo.button("Refresh", 'success', 'normal')
        refresh_btn.setIcon(QIcon("./Images/refresh.png"))
        refresh_btn.setIconSize(QSize(16, 16))
        refresh_btn.clicked.connect(self.refresh_history_table)
        header_layout.addWidget(refresh_btn)

        layout.addLayout(header_layout)

        self.history_table = QTableWidget()
        self.history_table.setStyleSheet(f"""
            QTableWidget {{
                background-color: {COLORS['light']};
                border: 2px solid {COLORS['light']};
                border-radius: 10px;
                gridline-color: {COLORS['gray']};
                font-size: 12px;
                color: #4f4f4f;
            }}
            QTableWidget::item {{
                padding: 8px;
            }}
            QTableWidget::item:selected {{
                background-color: {COLORS['primary']};
                color: white;
            }}
            QHeaderView::section {{
                background-color: {COLORS['primary']};
                color: white;
                padding: 8px;
                border: 1px solid {COLORS['primary']};
                font-weight: bold;
                font-size: 13px;
            }}
        """)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setOffset(2, 2)
        shadow.setColor(QColor(0, 0, 0, 30))
        self.history_table.setGraphicsEffect(shadow)

        self.history_table.setColumnCount(5)
        self.history_table.setHorizontalHeaderLabels([
            "Date", "Patient Name", "Status", "Receptionist", "View Details"
        ])

        header = self.history_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)

        self.history_table.verticalHeader().setVisible(False)
        self.history_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.history_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)

        layout.addWidget(self.history_table)

        return page

    def refresh_history_table(self):
        try:
            history_data = self.controller.get_transaction_history()
            self.history_table.setRowCount(0)

            if not history_data:
                self.history_table.setRowCount(1)
                self.history_table.setRowHeight(0, 50)
                no_data_item = QTableWidgetItem("No transaction history found")
                no_data_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                no_data_item.setForeground(QColor(COLORS['gray']))
                no_data_item.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Bold))
                self.history_table.setItem(0, 0, no_data_item)
                self.history_table.setSpan(0, 0, 1, 5)
                return

            for row, transaction in enumerate(history_data):
                self.history_table.insertRow(row)
                self.history_table.setRowHeight(row, 60)

                appointment_id = transaction.get('appointmentform_ID', '')

                date = transaction.get('date', 'N/A')
                date_item = QTableWidgetItem(str(date))
                date_item.setFont(QFont("harmonyos sans sc", 11))
                date_item.setForeground(QColor("#4f4f4f"))
                self.history_table.setItem(row, 0, date_item)

                patient = transaction.get('patient_name', 'N/A')
                patient_item = QTableWidgetItem(str(patient))
                patient_item.setFont(QFont("harmonyos sans sc", 11))
                patient_item.setForeground(QColor("#4f4f4f"))
                self.history_table.setItem(row, 1, patient_item)

                status = transaction.get('status', 'pending').lower()

                if status == 'noshow':
                    display_text = 'No-Show'
                elif status == 'success':
                    display_text = 'Success'
                elif status == 'failed':
                    display_text = 'Failed'
                elif status == 'pending':
                    display_text = 'Pending'
                elif status == 'accepted':
                    display_text = 'Accepted'
                elif status == 'rejected':
                    display_text = 'Rejected'
                else:
                    display_text = status.capitalize()

                status_item = QTableWidgetItem(display_text)
                status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                status_item.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Bold))

                if status == "success":
                    status_item.setForeground(QColor(COLORS['success']))
                elif status == "failed":
                    status_item.setForeground(QColor(COLORS['danger']))
                elif status == "pending":
                    status_item.setForeground(QColor(COLORS['warning']))
                elif status == "noshow":
                    status_item.setForeground(QColor(COLORS['gray']))
                elif status == "accepted":
                    status_item.setForeground(QColor(COLORS['accent']))
                elif status == "rejected":
                    status_item.setForeground(QColor(COLORS['danger']))
                else:
                    status_item.setForeground(QColor("#4f4f4f"))

                self.history_table.setItem(row, 2, status_item)

                receptionist = transaction.get('receptionist_name', 'N/A')
                receptionist_item = QTableWidgetItem(str(receptionist))
                receptionist_item.setFont(QFont("harmonyos sans sc", 11))
                receptionist_item.setForeground(QColor("#4f4f4f"))
                self.history_table.setItem(row, 3, receptionist_item)

                action_widget = QWidget()
                action_layout = QHBoxLayout(action_widget)
                action_layout.setContentsMargins(5, 5, 5, 5)
                action_layout.setSpacing(10)

                view_btn = QPushButton("View")
                view_btn.setFont(QFont("harmonyos sans sc", 10))
                view_btn.setMinimumSize(35, 30)
                view_btn.setStyleSheet(f"""
                    QPushButton {{
                        background-color: {COLORS['primary']};
                        color: white;
                        border: none;
                        border-radius: 5px;
                        padding: 8px 16px;
                        font-weight: bold;
                    }}
                    QPushButton:hover {{
                        background-color: {COLORS['primary_hover']};
                    }}
                """)
                view_btn.clicked.connect(lambda checked, app_id=appointment_id:
                                         self.view_appointment_details(app_id))
                action_layout.addWidget(view_btn)

                action_layout.addStretch()
                self.history_table.setCellWidget(row, 4, action_widget)

        except Exception as e:
            print(f"Error refreshing history table: {e}")
            self.history_table.setRowCount(1)
            self.history_table.setRowHeight(0, 50)
            error_item = QTableWidgetItem(f"Error loading history: {str(e)}")
            error_item.setForeground(QColor(COLORS['danger']))
            error_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            error_item.setFont(QFont("harmonyos sans sc", 11))
            self.history_table.setItem(0, 0, error_item)
            self.history_table.setSpan(0, 0, 1, 5)

    def view_appointment_details(self, appointment_id):
        try:
            appointment_data = self.controller.get_appointment_details(appointment_id)

            if not appointment_data:
                self.styled_message_box(
                    icon_type='warning',
                    title='Not Found',
                    text=f'Appointment #{appointment_id} not found.'
                ).exec()
                return

            dialog = AppointmentDetailsDialog(self, appointment_data)
            dialog.exec()

        except Exception as e:
            print(f"Error viewing appointment: {e}")
            self.styled_message_box(
                icon_type='critical',
                title='Error',
                text=f'Error loading appointment details:\n{str(e)}'
            ).exec()

    def open_report_dialog(self):
        try:
            dialog = ReportDialog(self, self.controller)
            dialog.exec()
        except Exception as e:
            print(f"Error opening report dialog: {e}")
            self.styled_message_box(
                icon_type='critical',
                title='Error',
                text=f'Error opening report dialog: {str(e)}'
            ).exec()

class AddStaffDialog(QDialog):
    def __init__(self, parent=None, controller=None):
        super().__init__(parent)
        self.controller = controller
        self.setup_ui()
        self.setup_window()

    def setup_window(self):
        self.setWindowTitle("Add Staff Account")
        self.setFixedSize(500, 550)
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['light']};
            }}
        """)

    def styled_message_box(self, icon_type='information', title='', text='', buttons=QMessageBox.StandardButton.Ok):
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle(title)
        msg_box.setText(text)

        msg_box.setStyleSheet(f"""
            QMessageBox {{
                background-color: {COLORS['light']};
            }}
            QMessageBox QLabel {{
                color: {COLORS['dark']};
            }}
            QMessageBox QPushButton {{
                background-color: {COLORS['primary']};
                color: white;
                border: 1px solid {COLORS['primary']};
                border-radius: 4px;
                padding: 5px 15px;
                font-weight: bold;
            }}
            QMessageBox QPushButton:hover {{
                background-color: {COLORS['primary_hover']};
                border: 1px solid {COLORS['primary_hover']};
            }}
        """)

        if icon_type == 'information':
            msg_box.setIcon(QMessageBox.Icon.Information)
        elif icon_type == 'warning':
            msg_box.setIcon(QMessageBox.Icon.Warning)
        elif icon_type == 'critical':
            msg_box.setIcon(QMessageBox.Icon.Critical)
        elif icon_type == 'question':
            msg_box.setIcon(QMessageBox.Icon.Question)

        msg_box.setStandardButtons(buttons)

        return msg_box

    def on_role_changed(self, role):
        if role == "Clinician":
            self.username_label.hide()
            self.username_edit.hide()
            self.password_label.hide()
            self.password_edit.hide()
            self.confirm_label.hide()
            self.confirm_edit.hide()
            self.specialization_label.show()
            self.specialization_edit.show()
            self.setFixedSize(500, 450)
        else:
            self.username_label.show()
            self.username_edit.show()
            self.password_label.show()
            self.password_edit.show()
            self.confirm_label.show()
            self.confirm_edit.show()
            self.specialization_label.hide()
            self.specialization_edit.hide()
            self.setFixedSize(500, 550)

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        title = QLabel("Add New Staff Account")
        title.setFont(QFont("harmonyos sans sc", 16, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {COLORS['primary']};")
        layout.addWidget(title)

        form_container = QFrame()
        form_container.setStyleSheet(f"""
            background-color: {COLORS['light']};
            border-radius: 10px;
            border: 1px solid {COLORS['gray']};
            padding: 15px;
        """)
        form_layout = QFormLayout(form_container)
        form_layout.setVerticalSpacing(12)
        form_layout.setHorizontalSpacing(20)

        self.fname_edit = self.create_line_edit("First Name")
        self.mname_edit = self.create_line_edit("Middle Name (Optional)")
        self.lname_edit = self.create_line_edit("Last Name")

        self.role_combo = QComboBox()
        self.role_combo.addItems(["Receptionist", "Clinician"])
        self.role_combo.setStyleSheet(f"""
                    QComboBox {{
                        padding: 8px;
                        border: 1px solid {COLORS['gray']};
                        border-radius: 6px;
                        font-size: 13px;
                        background-color: white;
                        color: {COLORS['dark']};
                        min-width: 200px;
                    }}
                    QComboBox:hover {{
                        border: 1px solid {COLORS['primary']};
                    }}
                    QComboBox QAbstractItemView {{
                        background-color: white;
                        color: {COLORS['dark']};
                        selection-background-color: {COLORS['primary']};
                        selection-color: white;
                        border: 1px solid {COLORS['gray']};
                        border-radius: 4px;
                    }}
                """)
        self.role_combo.currentTextChanged.connect(self.on_role_changed)

        self.phone_edit = self.create_line_edit("Contact Number")

        self.username_label = self.create_form_label_no_border("Username*:")
        self.username_edit = self.create_line_edit("Username for Login")
        form_layout.addRow(self.username_label, self.username_edit)

        self.password_label = self.create_form_label_no_border("Password*:")
        self.password_edit = self.create_line_edit("Password", is_password=True)
        form_layout.addRow(self.password_label, self.password_edit)

        self.confirm_label = self.create_form_label_no_border("Confirm*:")
        self.confirm_edit = self.create_line_edit("Confirm Password", is_password=True)
        form_layout.addRow(self.confirm_label, self.confirm_edit)

        form_layout.addRow(self.create_form_label_no_border("First Name*:"), self.fname_edit)
        form_layout.addRow(self.create_form_label_no_border("Middle Name:"), self.mname_edit)
        form_layout.addRow(self.create_form_label_no_border("Last Name*:"), self.lname_edit)
        form_layout.addRow(self.create_form_label_no_border("Role*:"), self.role_combo)
        form_layout.addRow(self.create_form_label_no_border("Contact Number*:"), self.phone_edit)

        self.specialization_label = self.create_form_label_no_border("Specialization*:")
        self.specialization_edit = self.create_line_edit("Specialization (e.g., Surgery)")

        self.specialization_label.hide()
        self.specialization_edit.hide()

        form_layout.addRow(self.specialization_label, self.specialization_edit)

        layout.addWidget(form_container)
        layout.addStretch()

        button_layout = QHBoxLayout()
        button_layout.addStretch()

        cancel_btn = CSSKodigo.button("Cancel", 'cancel', 'normal')
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)

        add_btn = CSSKodigo.button("Add Account", 'accent', 'normal')
        add_btn.clicked.connect(self.add_account)
        button_layout.addWidget(add_btn)

        layout.addLayout(button_layout)

    def create_form_label_no_border(self, text):
        label = QLabel(text)
        label.setFont(QFont("harmonyos sans sc", 12, QFont.Weight.Medium))
        label.setStyleSheet(f"""
            color: {COLORS['dark']}; 
            min-width: 140px;
            border: none;
            background-color: transparent;
            padding: 0px;
            margin: 0px;
        """)
        return label

    def create_line_edit(self, placeholder, is_password=False):
        edit = QLineEdit()
        edit.setPlaceholderText(placeholder)
        if is_password:
            edit.setEchoMode(QLineEdit.EchoMode.Password)
        edit.setStyleSheet(f"""
            QLineEdit {{
                padding: 8px;
                border: 1px solid {COLORS['gray']};
                border-radius: 6px;
                font-size: 13px;
                background-color: white;
                color: {COLORS['dark']};
                min-width: 200px;
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS['primary']};
            }}
        """)
        return edit

    def add_account(self):

        try:
            fname = self.fname_edit.text().strip()
            mname = self.mname_edit.text().strip()
            lname = self.lname_edit.text().strip()
            phone = self.phone_edit.text().strip()
            role = self.role_combo.currentText().lower()

            if not all([fname, lname, phone]):
                msg_box = self.styled_message_box(
                    icon_type='warning',
                    title='Missing Information',
                    text='Please fill in all required fields (*)'
                )
                msg_box.exec()
                return

            if not phone.isdigit() or len(phone) < 10:
                msg_box = self.styled_message_box(
                    icon_type='warning',
                    title='Invalid Phone',
                    text='Please enter a valid phone number (at least 10 digits)'
                )
                msg_box.exec()
                return

            username = None
            password = None

            if role == 'receptionist':
                username = self.username_edit.text().strip()
                password = self.password_edit.text()
                confirm_password = self.confirm_edit.text()

                if not username or not password:
                    msg_box = self.styled_message_box(
                        icon_type='warning',
                        title='Missing Information',
                        text='Please fill in username and password for receptionist'
                    )
                    msg_box.exec()
                    return

                if len(password) < 3:
                    msg_box = self.styled_message_box(
                        icon_type='warning',
                        title='Weak Password',
                        text='3 characters or more'
                    )
                    msg_box.exec()
                    return

                if password != confirm_password:
                    msg_box = self.styled_message_box(
                        icon_type='warning',
                        title='Password Mismatch',
                        text='Passwords do not match'
                    )
                    msg_box.exec()
                    return

            specialization = None
            if role == 'clinician':
                specialization = self.specialization_edit.text().strip()
                if not specialization:
                    msg_box = self.styled_message_box(
                        icon_type='warning',
                        title='Missing Information',
                        text='Please enter specialization for clinician'
                    )
                    msg_box.exec()
                    return

            staff_data = {
                'fname': fname,
                'mname': mname if mname else '',
                'lname': lname,
                'phone': phone,
                'role': role,
                'username': username,
                'password': password,
                'specialization': specialization
            }

            success, message = self.controller.add_staff_account(staff_data)

            if success:
                msg_box = self.styled_message_box(
                    icon_type='information',
                    title='Success',
                    text=message
                )
                msg_box.exec()
                self.accept()
            else:
                msg_box = self.styled_message_box(
                    icon_type='critical',
                    title='Error',
                    text=message
                )
                msg_box.exec()

        except Exception as e:
            msg_box = self.styled_message_box(
                icon_type='critical',
                title='Error',
                text=f'An error occurred: {str(e)}'
            )
            msg_box.exec()


class EditStaffDialog(QDialog):
    def __init__(self, parent=None, controller=None, staff_id=None):
        super().__init__(parent)
        self.controller = controller
        self.staff_id = staff_id
        self.original_data = None
        self.setup_ui()
        self.setup_window()
        self.load_staff_data()

    def setup_window(self):
        self.setWindowTitle("Edit Staff Account")
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['light']};
            }}
        """)

    def styled_message_box(self, icon_type='information', title='', text='', buttons=QMessageBox.StandardButton.Ok):
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle(title)
        msg_box.setText(text)

        msg_box.setStyleSheet(f"""
            QMessageBox {{
                background-color: {COLORS['light']};
            }}
            QMessageBox QLabel {{
                color: {COLORS['dark']};
            }}
            QMessageBox QPushButton {{
                background-color: {COLORS['primary']};
                color: white;
                border: 1px solid {COLORS['primary']};
                border-radius: 4px;
                padding: 5px 15px;
                font-weight: bold;
            }}
            QMessageBox QPushButton:hover {{
                background-color: {COLORS['primary_hover']};
                border: 1px solid {COLORS['primary_hover']};
            }}
        """)

        if icon_type == 'information':
            msg_box.setIcon(QMessageBox.Icon.Information)
        elif icon_type == 'warning':
            msg_box.setIcon(QMessageBox.Icon.Warning)
        elif icon_type == 'critical':
            msg_box.setIcon(QMessageBox.Icon.Critical)
        elif icon_type == 'question':
            msg_box.setIcon(QMessageBox.Icon.Question)

        msg_box.setStandardButtons(buttons)
        return msg_box

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        title = QLabel("Edit Staff Account")
        title.setFont(QFont("harmonyos sans sc", 16, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {COLORS['primary']};")
        layout.addWidget(title)

        form_container = QFrame()
        form_container.setStyleSheet(f"""
            background-color: {COLORS['light']};
            border-radius: 10px;
            border: 1px solid {COLORS['gray']};
            padding: 15px;
        """)
        form_layout = QFormLayout(form_container)
        form_layout.setVerticalSpacing(12)
        form_layout.setHorizontalSpacing(20)

        self.fname_edit = self.create_line_edit("First Name")
        self.mname_edit = self.create_line_edit("Middle Name (Optional)")
        self.lname_edit = self.create_line_edit("Last Name")

        self.role_label = QLabel()
        self.role_label.setFont(QFont("harmonyos sans sc", 12, QFont.Weight.Medium))
        self.role_label.setStyleSheet(f"color: {COLORS['dark']}; min-height: 20px;")
        form_layout.addRow(self.create_form_label_no_border("Role:"), self.role_label)

        self.phone_edit = self.create_line_edit("Contact Number")

        self.username_label = self.create_form_label_no_border("Username:")
        self.username_edit = self.create_line_edit("Username")
        form_layout.addRow(self.username_label, self.username_edit)

        self.password_label = self.create_form_label_no_border("New Password:")
        self.password_edit = self.create_line_edit("Leave blank to keep current", is_password=True)
        form_layout.addRow(self.password_label, self.password_edit)

        self.confirm_label = self.create_form_label_no_border("Confirm:")
        self.confirm_edit = self.create_line_edit("Confirm new password", is_password=True)
        form_layout.addRow(self.confirm_label, self.confirm_edit)

        self.specialization_label = self.create_form_label_no_border("Specialization:")
        self.specialization_edit = self.create_line_edit("Specialization")
        form_layout.addRow(self.specialization_label, self.specialization_edit)

        form_layout.addRow(self.create_form_label_no_border("First Name*:"), self.fname_edit)
        form_layout.addRow(self.create_form_label_no_border("Middle Name:"), self.mname_edit)
        form_layout.addRow(self.create_form_label_no_border("Last Name*:"), self.lname_edit)
        form_layout.addRow(self.create_form_label_no_border("Contact Number*:"), self.phone_edit)

        activation_frame = QFrame()
        activation_frame.setStyleSheet(f"""
            background-color: {COLORS['light']};
            border: 1px solid {COLORS['gray']};
            border-radius: 8px;
            padding: 10px;
        """)
        activation_layout = QVBoxLayout(activation_frame)

        activation_title = QLabel("Account Status")
        activation_title.setFont(QFont("harmonyos sans sc", 12, QFont.Weight.Bold))
        activation_title.setStyleSheet(f"color: {COLORS['dark']}; border: none;")
        activation_layout.addWidget(activation_title)

        self.active_checkbox = QCheckBox("Account is active")
        self.active_checkbox.setFont(QFont("harmonyos sans sc", 11))
        self.active_checkbox.setStyleSheet(f"""
            QCheckBox {{
                color: {COLORS['dark']};
                spacing: 8px;
                border: none;
            }}
            QCheckBox::indicator {{
                width: 18px;
                height: 18px;
            }}
            QCheckBox::indicator:checked {{
                background-color: {COLORS['success']};
                border: 2px solid {COLORS['success']};
            }}
            QCheckBox::indicator:unchecked {{
                background-color: {COLORS['danger']};
                border: 2px solid {COLORS['danger']};
            }}
        """)
        activation_layout.addWidget(self.active_checkbox)

        status_note = QLabel("Inactive accounts cannot log in and won't appear in dropdowns")
        status_note.setFont(QFont("harmonyos sans sc", 10))
        status_note.setStyleSheet(f"color: {COLORS['gray']}; font-style: italic; margin-top: 5px; border: none;")
        status_note.setWordWrap(True)
        activation_layout.addWidget(status_note)

        form_layout.addRow(activation_frame)

        layout.addWidget(form_container)
        layout.addStretch()

        button_layout = QHBoxLayout()
        button_layout.addStretch()

        cancel_btn = CSSKodigo.button("Cancel", 'cancel', 'normal')
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)

        save_btn = CSSKodigo.button("Save Changes", 'accent', 'normal')
        save_btn.clicked.connect(self.save_changes)
        button_layout.addWidget(save_btn)

        layout.addLayout(button_layout)

    def create_form_label_no_border(self, text):
        label = QLabel(text)
        label.setFont(QFont("harmonyos sans sc", 12, QFont.Weight.Medium))
        label.setStyleSheet(f"""
            color: {COLORS['dark']}; 
            min-width: 140px;
            border: none;
            background-color: transparent;
            padding: 0px;
            margin: 0px;
        """)
        return label

    def create_line_edit(self, placeholder, is_password=False):
        edit = QLineEdit()
        edit.setPlaceholderText(placeholder)
        if is_password:
            edit.setEchoMode(QLineEdit.EchoMode.Password)
        edit.setStyleSheet(f"""
            QLineEdit {{
                padding: 8px;
                border: 1px solid {COLORS['gray']};
                border-radius: 6px;
                font-size: 13px;
                background-color: white;
                color: {COLORS['dark']};
                min-width: 200px;
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS['primary']};
            }}
        """)
        return edit

    def load_staff_data(self):
        try:
            staff_data = self.controller.get_staff_by_id(self.staff_id)
            if not staff_data:
                self.styled_message_box('critical', 'Error', 'Staff not found').exec()
                self.reject()
                return

            self.original_data = staff_data

            self.fname_edit.setText(staff_data.get('FName', ''))
            self.mname_edit.setText(staff_data.get('MName', ''))
            self.lname_edit.setText(staff_data.get('LName', ''))
            self.phone_edit.setText(staff_data.get('contact_number', ''))

            role = staff_data.get('role', '').capitalize()
            self.role_label.setText(role)

            if role.lower() == 'clinician':
                self.username_label.hide()
                self.username_edit.hide()
                self.password_label.hide()
                self.password_edit.hide()
                self.confirm_label.hide()
                self.confirm_edit.hide()
                self.specialization_label.show()
                self.specialization_edit.show()
                self.specialization_edit.setText(staff_data.get('specialization', ''))
            else:
                self.username_label.show()
                self.username_edit.show()
                self.password_label.show()
                self.password_edit.show()
                self.confirm_label.show()
                self.confirm_edit.show()
                self.specialization_label.hide()
                self.specialization_edit.hide()
                self.username_edit.setText(staff_data.get('username', ''))

            is_active = staff_data.get('is_active', True)
            self.active_checkbox.setChecked(is_active)

        except Exception as e:
            print(f"Error loading staff data: {e}")
            self.styled_message_box('critical', 'Error', f'Error loading data: {str(e)}').exec()
            self.reject()

    def save_changes(self):
        try:
            fname = self.fname_edit.text().strip()
            lname = self.lname_edit.text().strip()
            phone = self.phone_edit.text().strip()

            if not all([fname, lname, phone]):
                self.styled_message_box('warning', 'Missing Information',
                                        'Please fill in all required fields (*)').exec()
                return

            if not phone.isdigit() or len(phone) < 10:
                self.styled_message_box('warning', 'Invalid Phone',
                                        'Please enter a valid phone number').exec()
                return

            update_data = {
                'staff_id': self.staff_id,
                'fname': fname,
                'mname': self.mname_edit.text().strip(),
                'lname': lname,
                'phone': phone,
                'is_active': self.active_checkbox.isChecked()
            }

            role = self.original_data.get('role', '')

            if role == 'clinician':
                specialization = self.specialization_edit.text().strip()
                if not specialization:
                    self.styled_message_box('warning', 'Missing Information',
                                            'Please enter specialization').exec()
                    return
                update_data['specialization'] = specialization
            else:
                username = self.username_edit.text().strip()
                if not username:
                    self.styled_message_box('warning', 'Missing Information',
                                            'Please enter username').exec()
                    return
                update_data['username'] = username

                password = self.password_edit.text()
                if password:
                    confirm = self.confirm_edit.text()
                    if password != confirm:
                        self.styled_message_box('warning', 'Password Mismatch',
                                                'Passwords do not match').exec()
                        return
                    if len(password) < 3:
                        self.styled_message_box('warning', 'Weak Password',
                                                'Password must be at least 3 characters').exec()
                        return
                    update_data['password'] = password

            success, message = self.controller.update_staff(update_data)

            if success:
                self.styled_message_box('information', 'Success', message).exec()
                self.accept()
            else:
                self.styled_message_box('critical', 'Error', message).exec()

        except Exception as e:
            print(f"Error saving changes: {e}")
            self.styled_message_box('critical', 'Error', f'An error occurred: {str(e)}').exec()


class AppointmentDetailsDialog(QDialog):
    def __init__(self, parent=None, appointment_data=None):
        super().__init__(parent)
        self.appointment_data = appointment_data or {}
        self.setup_ui()
        self.setup_window()

    def setup_window(self):
        self.setWindowTitle("Appointment Details")
        self.setFixedSize(700, 750)
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['light']};
                color: {COLORS['dark']};
            }}
        """)

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        header_container = QFrame()
        header_container.setStyleSheet(f"""
            background-color: {COLORS['primary']};
            border: none;
            border-top-left-radius: 8px;
            border-top-right-radius: 8px;
        """)
        header_layout = QVBoxLayout(header_container)
        header_layout.setContentsMargins(30, 25, 30, 25)

        title = QLabel(f"Appointment #{self.appointment_data.get('appointmentform_ID', 'N/A')}")
        title.setFont(QFont("harmonyos sans sc", 20, QFont.Weight.Bold))
        title.setStyleSheet(f"color: white; margin-bottom: 10px;")
        header_layout.addWidget(title)

        status = self.appointment_data.get('status', '').capitalize()
        status_color = COLORS['gray']
        if status.lower() == "success":
            status_color = COLORS['success']
        elif status.lower() == "failed":
            status_color = COLORS['danger']
        elif status.lower() == "pending":
            status_color = COLORS['warning']
        elif status.lower() == "accepted":
            status_color = COLORS['accent']

        status_label = QLabel(f"Status: {status}")
        status_label.setFont(QFont("harmonyos sans sc", 12, QFont.Weight.Bold))
        status_label.setStyleSheet(f"""
            background-color: {status_color};
            color: white;
            padding: 6px 15px;
            border-radius: 12px;
        """)
        status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(status_label)

        layout.addWidget(header_container)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet(f"""
            QScrollArea {{
                border: 1px solid {COLORS['light']};
                border-radius: 0px;
                background-color: {COLORS['light']};
            }}
            QScrollArea > QWidget > QWidget {{
                background-color: {COLORS['light']};
            }}
        """)

        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setSpacing(15)
        content_layout.setContentsMargins(25, 25, 25, 25)

        appt_group = QGroupBox("Appointment Information")
        appt_group.setStyleSheet(f"""
            QGroupBox {{
                font-weight: bold;
                font-size: 14px;
                color: {COLORS['dark']};
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                margin-top: 10px;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }}
        """)

        appt_layout = QFormLayout(appt_group)
        appt_layout.setVerticalSpacing(8)
        appt_layout.setHorizontalSpacing(20)

        appt_details = [
            ("Created Date", self.appointment_data.get('created_date', 'N/A')),
            ("Scheduled Date", self.appointment_data.get('scheduled_date', 'N/A')),
            ("Priority Level", self.appointment_data.get('priority_level', 'N/A')),
            ("Triage Description", self.appointment_data.get('triage_description', 'N/A')),
        ]

        for label, value in appt_details:
            label_widget = QLabel(label + ":")
            label_widget.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Medium))
            label_widget.setStyleSheet(f"color: {COLORS['dark']}; min-width: 160px;")

            value_widget = QLabel(str(value))
            value_widget.setFont(QFont("harmonyos sans sc", 11))
            value_widget.setStyleSheet(f"color: {COLORS['dark']};")
            value_widget.setWordWrap(True)

            appt_layout.addRow(label_widget, value_widget)

        concern_label = QLabel("Concern:")
        concern_label.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Medium))
        concern_label.setStyleSheet(f"color: {COLORS['dark']}; min-width: 160px;")

        concern_value = QTextEdit()
        concern_value.setPlainText(self.appointment_data.get('concern', 'No concern provided'))
        concern_value.setReadOnly(True)
        concern_value.setMaximumHeight(80)
        concern_value.setStyleSheet(f"""
            font-family: 'HarmonyOS Sans SC'; 
            font-size: 11px;
            border: 1px solid #E0E0E0;
            border-radius: 4px;
            padding: 8px;
            background-color: white;
            color: #4f4f4f;
        """)

        appt_layout.addRow(concern_label, concern_value)

        postnote_label = QLabel("Post-Appointment Note:")
        postnote_label.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Medium))
        postnote_label.setStyleSheet(f"color: {COLORS['dark']}; min-width: 160px;")

        postnote_value = QTextEdit()
        postnote_value.setPlainText(self.appointment_data.get('postnote', 'None'))
        postnote_value.setReadOnly(True)
        postnote_value.setMaximumHeight(80)
        postnote_value.setStyleSheet(f"""
            font-family: 'HarmonyOS Sans SC'; 
            font-size: 11px;
            border: 1px solid #E0E0E0;
            border-radius: 4px;
            padding: 8px;
            background-color: white;
        """)

        appt_layout.addRow(postnote_label, postnote_value)

        content_layout.addWidget(appt_group)

        owner_group = QGroupBox("Owner & Pet Information")
        owner_group.setStyleSheet(f"""
            QGroupBox {{
                font-weight: bold;
                font-size: 14px;
                color: {COLORS['dark']};
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                margin-top: 10px;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }}
        """)

        owner_layout = QFormLayout(owner_group)
        owner_layout.setVerticalSpacing(8)
        owner_layout.setHorizontalSpacing(20)

        owner_details = [
            ("Owner Name", self.appointment_data.get('owner_name', 'N/A')),
            ("Phone Number", self.appointment_data.get('owner_phone', 'N/A')),
            ("Pet Name", self.appointment_data.get('pet_name', 'N/A')),
            ("Species", self.appointment_data.get('species', 'N/A')),
            ("Breed", self.appointment_data.get('breed', 'N/A')),
            ("Gender", self.appointment_data.get('gender', 'N/A')),
            ("Date of Birth", self.appointment_data.get('pet_dob', 'N/A')),
        ]

        for label, value in owner_details:
            label_widget = QLabel(label + ":")
            label_widget.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Medium))
            label_widget.setStyleSheet(f"color: {COLORS['dark']}; min-width: 160px;")

            value_widget = QLabel(str(value))
            value_widget.setFont(QFont("harmonyos sans sc", 11))
            value_widget.setStyleSheet(f"color: {COLORS['dark']};")

            owner_layout.addRow(label_widget, value_widget)

        content_layout.addWidget(owner_group)

        staff_group = QGroupBox("Staff Information")
        staff_group.setStyleSheet(f"""
            QGroupBox {{
                font-weight: bold;
                font-size: 14px;
                color: {COLORS['dark']};
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                margin-top: 10px;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }}
        """)

        staff_layout = QFormLayout(staff_group)
        staff_layout.setVerticalSpacing(8)
        staff_layout.setHorizontalSpacing(20)

        staff_details = [
            ("Receptionist", self.appointment_data.get('receptionist_name', 'N/A')),
            ("Clinician", self.appointment_data.get('clinician_name', 'N/A')),
            ("Specialization", self.appointment_data.get('specialization', 'N/A')),
            ("Consultation Fee", f"${self.appointment_data.get('consultation_fee', '0'):,.2f}"),
        ]

        for label, value in staff_details:
            label_widget = QLabel(label + ":")
            label_widget.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Medium))
            label_widget.setStyleSheet(f"color: {COLORS['dark']}; min-width: 160px;")

            value_widget = QLabel(str(value))
            value_widget.setFont(QFont("harmonyos sans sc", 11))
            value_widget.setStyleSheet(f"color: {COLORS['dark']};")

            staff_layout.addRow(label_widget, value_widget)

        content_layout.addWidget(staff_group)
        content_layout.addStretch()

        scroll.setWidget(content_widget)
        layout.addWidget(scroll)

        buttons_container = QFrame()
        buttons_container.setStyleSheet(f"""
            background-color: {COLORS['light']};
            border-top: 1px solid #E0E0E0;
            padding: 20px;
        """)
        buttons_layout = QHBoxLayout(buttons_container)
        buttons_layout.setContentsMargins(20, 10, 20, 10)

        close_btn = QPushButton("Close")
        close_btn.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Bold))
        close_btn.setMinimumSize(100, 45)
        close_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['primary']};
                color: white;
                border: none;
                border-radius: 6px;
                padding: 0 20px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {COLORS['primary_hover']};
            }}
        """)
        close_btn.clicked.connect(self.accept)

        buttons_layout.addStretch()
        buttons_layout.addWidget(close_btn)
        buttons_layout.addStretch()

        layout.addWidget(buttons_container)


class ReportDialog(QDialog):
    def __init__(self, parent=None, controller=None):
        super().__init__(parent)
        self.controller = controller
        self.setup_ui()
        self.setup_window()

    def setup_window(self):
        self.setWindowTitle("Generate Monthly Report")
        self.setFixedSize(450, 280)
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['light']};
                color: {COLORS['dark']};
            }}
        """)

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        title = QLabel("Generate Monthly Report")
        title.setFont(QFont("harmonyos sans sc", 16, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {COLORS['primary']};")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        form_layout = QFormLayout()
        form_layout.setVerticalSpacing(15)
        form_layout.setHorizontalSpacing(15)
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)

        month_label = QLabel("Select Month:")
        month_label.setFont(QFont("harmonyos sans sc", 12, QFont.Weight.Medium))
        month_label.setStyleSheet(f"color: {COLORS['dark']};")

        self.month_combo = QComboBox()
        months = [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ]
        current_month = datetime.now().month
        self.month_combo.addItems(months)
        self.month_combo.setCurrentIndex(current_month - 1)
        self.month_combo.setStyleSheet(f"""
            QComboBox {{
                padding: 10px;
                border: 1px solid {COLORS['gray']};
                border-radius: 6px;
                font-size: 13px;
                background-color: white;
                color: {COLORS['dark']};
                min-width: 200px;
            }}
            QComboBox:hover {{
                border: 1px solid {COLORS['primary']};
            }}
            QComboBox::drop-down {{
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 20px;
                border-left-width: 1px;
                border-left-color: {COLORS['gray']};
                border-left-style: solid;
            }}
            QComboBox QAbstractItemView {{
                background-color: white;
                color: {COLORS['dark']};
                selection-background-color: {COLORS['primary']};
                selection-color: white;
                border: 1px solid {COLORS['gray']};
            }}
            QComboBox QAbstractItemView::item {{
                padding: 5px;
                min-height: 25px;
            }}
        """)

        # Year input
        year_label = QLabel("Year:")
        year_label.setFont(QFont("harmonyos sans sc", 12, QFont.Weight.Medium))
        year_label.setStyleSheet(f"color: {COLORS['dark']};")

        self.year_edit = QLineEdit()
        self.year_edit.setText(str(datetime.now().year))
        self.year_edit.setValidator(QIntValidator(2000, 2100))
        self.year_edit.setStyleSheet(f"""
            QLineEdit {{
                padding: 10px;
                border: 1px solid {COLORS['gray']};
                border-radius: 6px;
                font-size: 13px;
                background-color: white;
                color: {COLORS['dark']};
                min-width: 200px;
            }}
            QLineEdit:hover {{
                border: 1px solid {COLORS['primary']};
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS['primary']};
            }}
        """)

        form_layout.addRow(month_label, self.month_combo)
        form_layout.addRow(year_label, self.year_edit)

        layout.addLayout(form_layout)
        layout.addStretch()

        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()

        cancel_btn = CSSKodigo.button("Cancel", 'cancel', 'normal')
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)

        generate_btn = CSSKodigo.button("Generate Report", 'success', 'normal')
        generate_btn.clicked.connect(self.generate_report)
        button_layout.addWidget(generate_btn)

        layout.addLayout(button_layout)

    def generate_report(self):
        try:
            month = self.month_combo.currentIndex() + 1
            year = int(self.year_edit.text())

            success, message = self.controller.generate_monthly_report(month, year)

            if success:
                self.styled_message_box('information', 'Success',
                                        f'Monthly report generated successfully!\n\n{message}').exec()
                self.accept()
            else:
                self.styled_message_box('warning', 'Report Generation Failed', message).exec()

        except ValueError:
            self.styled_message_box('warning', 'Invalid Input',
                                    'Please enter a valid year (2000-2100).').exec()
        except Exception as e:
            self.styled_message_box('critical', 'Error',
                                    f'An error occurred: {str(e)}').exec()

    def styled_message_box(self, icon_type='information', title='', text='', buttons=QMessageBox.StandardButton.Ok):
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle(title)
        msg_box.setText(text)
        msg_box.setStyleSheet(f"""
            QMessageBox {{
                background-color: {COLORS['light']};
            }}
            QMessageBox QLabel {{
                color: {COLORS['dark']};
            }}
            QMessageBox QPushButton {{
                background-color: {COLORS['primary']};
                color: white;
                border: 1px solid {COLORS['primary']};
                border-radius: 4px;
                padding: 5px 15px;
                font-weight: bold;
            }}
            QMessageBox QPushButton:hover {{
                background-color: {COLORS['primary_hover']};
            }}
        """)

        if icon_type == 'information':
            msg_box.setIcon(QMessageBox.Icon.Information)
        elif icon_type == 'warning':
            msg_box.setIcon(QMessageBox.Icon.Warning)
        elif icon_type == 'critical':
            msg_box.setIcon(QMessageBox.Icon.Critical)

        msg_box.setStandardButtons(buttons)
        return msg_box