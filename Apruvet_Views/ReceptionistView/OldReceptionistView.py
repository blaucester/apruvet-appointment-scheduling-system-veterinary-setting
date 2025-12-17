from PyQt6.QtCore import Qt, QDate, QSize
from datetime import date, datetime
from PyQt6.QtWidgets import (
    QMainWindow, QLabel, QPushButton, QLineEdit, QWidget, QVBoxLayout,
    QMessageBox, QApplication, QFrame, QHBoxLayout, QStackedWidget,
    QTableWidget, QTableWidgetItem, QDialog, QTextEdit, QFormLayout,
    QDateEdit, QComboBox, QHeaderView, QAbstractItemView, QGraphicsDropShadowEffect,
    QProgressBar, QGridLayout, QGroupBox, QScrollArea
)
from PyQt6.QtGui import QFont, QIcon, QColor, QPixmap

COLORS = {
    'primary': '#3E5FC2',
    'primary_hover': '#4C6BC8',
    'accent': '#E53078',
    'accent_hover': '#E84385',
    'success': '#27AE60',
    'success_hover': '#2ECC71',
    'cancel': '#95A5A6',
    'cancel_hover': '#7F8C8D',
    'danger': '#962828',
    'danger_hover': '#DA4B4B',
    'light': '#FAFAFE',
    'dark': '#4F4F4F',
    'gray': '#7F8C8D',
}

STYLES = {
    'button_base': """
        QPushButton {{
            background-color: {bg};
            color: {fg};
            border: 1px solid {bg};
            padding: {padding};
            border-radius: 4px;
            font-family: 'HarmonyOS Sans SC';
            font-weight: bold;
        }}
        QPushButton:hover {{ background-color: {hover}; }}
    """,
    'nav_button': """
        QPushButton {{
            height: 120px; 
            background-color: {bg};
            color: {fg};
            border: 4px solid {light};
            padding: 0 20px;
            font-family: 'HarmonyOS Sans SC';
            font-size: 18pt;
            font-weight: bold;
            margin-bottom: -16px;
            border-radius: 18px;
        }}
        QPushButton:checked {{
            background-color: {light};
            color: {bg};
            border-bottom: 7px solid transparent;
        }}
        QPushButton:hover {{ background-color: {hover}; }}
        QPushButton:checked:hover {{ background-color: {light}; }}
    """.format(bg=COLORS['primary'], fg=COLORS['light'], hover=COLORS['primary_hover'], light=COLORS['light']),
    'table': """
        QTableWidget {{
            border: none;
            gridline-color: {dark};
            font-family: 'HarmonyOS Sans SC';
            font-size: 11px;
        }}
        QTableWidget::item {{ padding: 4px; color: {dark}; }}
        QHeaderView::section {{
            background-color: {primary};
            color: {light};
            border: none;
            padding: 4px;
            border: 1px solid {dark};
            font-family: 'HarmonyOS Sans SC';
            font-weight: bold;
            font-size: 11px;
        }}
    """.format(light=COLORS['light'], dark=COLORS['dark'], primary=COLORS['primary']),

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
    """,

    'table': """
        QTableWidget {{
            border: none;
            gridline-color: {dark};
            font-family: 'HarmonyOS Sans SC';
            font-size: 11px;
        }}
        QTableWidget::item {{ padding: 4px; color: {dark}; }}
        QHeaderView::section {{
            background-color: {primary};
            color: {light};
            border: none;
            padding: 4px;
            border: 1px solid {dark};
            font-family: 'HarmonyOS Sans SC';
            font-weight: bold;
            font-size: 11px;
        }}
    """.format(light=COLORS['light'], dark=COLORS['dark'], primary=COLORS['primary']),
}

FONTS = {
    'header': ('HarmonyOS Sans SC', 16, QFont.Weight.Bold),
    'subheader': ('HarmonyOS Sans SC', 16, QFont.Weight.Normal),
    'body_bold': ('HarmonyOS Sans SC', 12, QFont.Weight.Normal),
    'body': ('HarmonyOS Sans SC', 11, QFont.Weight.Normal),
    'body_light': ('HarmonyOS Sans SC', 10, QFont.Weight.ExtraLight),
    'large_number': ('OCR A', 32, QFont.Weight.Bold),
    'medium_number': ('OCR A', 28, QFont.Weight.Bold),
    'button_large': ('HarmonyOS Sans SC', 16, QFont.Weight.Bold),
    'button_normal': ('HarmonyOS Sans SC', 12, QFont.Weight.Bold),
    'button_small': ('HarmonyOS Sans SC', 10, QFont.Weight.Bold),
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
            'cancel': (COLORS['cancel'], COLORS['cancel_hover'], 'white'),
            'danger': (COLORS['danger'], COLORS['danger_hover'], 'white'),
        }

        bg, hover, fg = color_map.get(type, color_map['primary'])

        if size == 'small':
            font_size = '10px'
        elif size == 'large':
            font_size = '16px'
        else:
            font_size = '12px'

        btn.setStyleSheet(STYLES['button_base'].format(bg=bg, hover=hover, fg=fg, padding=padding) + f"""
            font-family: 'HarmonyOS Sans SC';
            font-size: {font_size};
            font-weight: bold;
        """)

        return btn

    @staticmethod
    def table(headers):
        table = QTableWidget()
        table.setColumnCount(len(headers))
        table.setHorizontalHeaderLabels(headers)
        table.setStyleSheet(STYLES['table'])
        table.verticalHeader().setVisible(False)
        table.setAlternatingRowColors(True)
        table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        font_family, size_pt, weight = FONTS['body']
        table.setFont(QFont(font_family, size_pt, weight))
        return table

    @staticmethod
    def dialog(title, width=400, height=300, parent=None):
        dialog = QDialog(parent)
        dialog.setWindowTitle(title)
        dialog.resize(width, height)
        dialog.setMinimumSize(width, height)
        dialog.setWindowIcon(QIcon("././Images/windowicon.png"))
        dialog.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['light']};
                color: {COLORS['dark']};
                font-family: 'HarmonyOS Sans SC';
            }}
            QLabel {{
                color: {COLORS['dark']};
                font-family: 'HarmonyOS Sans SC';
                font-size: 11px;
                border: none;
                background-color: transparent; 
                padding: 0px;           
                margin: 0px;            
            }}
            QLineEdit, QComboBox, QTextEdit, QDateEdit {{
                font-family: 'HarmonyOS Sans SC';
                font-size: 11px;
                padding: 6px;
                border: 1px solid #E0E0E0;
                border-radius: 4px;
                background-color: white;
                color: {COLORS['dark']};
            }}
            QLineEdit:focus, QComboBox:focus, QTextEdit:focus, QDateEdit:focus {{
                border: 1px solid {COLORS['accent']};
            }}
            QComboBox::item {{
                color: {COLORS['dark']};
                font-family: 'HarmonyOS Sans SC';
            }}
            QComboBox QAbstractItemView {{
                background-color: white;
                color: {COLORS['dark']};
                font-family: 'HarmonyOS Sans SC';
                selection-background-color: {COLORS['accent']};
                selection-color: white;
            }}
            QTextEdit {{
                color: {COLORS['dark']};
                font-family: 'HarmonyOS Sans SC';
            }}
        """)
        return dialog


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
        title_lbl.setFont(QFont("HarmonyOS Sans SC", 14, QFont.Weight.Medium))
        title_lbl.setStyleSheet(f"""
            color: {COLORS['dark']};
            font-family: 'HarmonyOS Sans SC';
            font-size: 14pt;
            font-weight: 500;
        """)

        self.value_lbl = QLabel(str(value))
        self.value_lbl.setFont(QFont("OCR A", 36, QFont.Weight.Bold))
        self.value_lbl.setStyleSheet(f"""
            color: {color};
            font-family: 'OCR A';
            font-size: 36pt;
            font-weight: bold;
        """)

        content.addWidget(title_lbl)
        content.addWidget(self.value_lbl)
        content.addStretch()

        layout.addWidget(container)

    def update_value(self, value):
        self.value_lbl.setText(str(value))


class ReceptionistMainWindow(QMainWindow):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setup_window()
        self.set_messagebox_style()
        self.init_ui()

    def set_messagebox_style(self):
        self.setStyleSheet(f"""
            QMessageBox {{
                background-color: {COLORS['primary']};
                color: #4f4f4f;
            }}

            QMessageBox QLabel {{
                color: #4f4f4f;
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

    def setup_window(self):
        self.setWindowTitle("ApruVET RECEPTIONIST")
        self.setFixedSize(1150, 580)
        screen = QApplication.primaryScreen().geometry()
        self.move((screen.width() - 1150) // 2, (screen.height() - 580) // 2)
        self.setWindowIcon(QIcon("././Images/windowicon.png"))

    def init_ui(self):
        central = QWidget()
        central.setStyleSheet(f"background-color: {COLORS['primary']};")
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 32, 0, 0)
        main_layout.setSpacing(0)

        nav_frame = self.create_navigation()

        self.stack = QStackedWidget()
        self.stack.setStyleSheet(f"""
            background-color: {COLORS['light']}; 
            color: {COLORS['primary']};
            font-family: 'HarmonyOS Sans SC';
        """)
        self.stack.addWidget(self.create_home_page())
        self.stack.addWidget(self.create_pending_page())
        self.stack.addWidget(self.create_patients_page())

        main_layout.addWidget(nav_frame)
        main_layout.addWidget(self.stack)

        self.refresh_home()
        self.refresh_pending()
        self.refresh_owners()

    def showEvent(self, event):
        super().showEvent(event)
        self.refresh_home()
        self.refresh_pending()
        self.refresh_owners()

    def create_navigation(self):
        nav = QFrame()
        nav.setMaximumHeight(80)

        layout = QHBoxLayout(nav)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(8)

        buttons = ['HOME', 'PENDING', 'PATIENT', 'LOG OUT']
        self.nav_buttons = []

        for i, text in enumerate(buttons):
            btn = QPushButton(text)
            btn.setCheckable(True)
            btn.setAutoExclusive(True)
            font_family, size_pt, weight = FONTS['button_large']
            btn.setFont(QFont(font_family, size_pt, weight))

            if text == 'LOG OUT':
                style = STYLES['logout_button']
                btn.clicked.connect(self.handle_logout)
            else:
                style = STYLES['nav_button']
                btn.clicked.connect(lambda checked, idx=i: self.handle_nav(idx))

            btn.setStyleSheet(style)
            if i == 0:
                btn.setChecked(True)

            self.nav_buttons.append(btn)
            layout.addWidget(btn)

        return nav

    def handle_logout(self):
        try:
            reply = QMessageBox.question(
                self,
                'Logout Confirmation',
                'Are you sure you want to logout?',
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )

            if reply == QMessageBox.StandardButton.Yes:
                self.controller.handle_logout(self)

        except Exception as e:
            print(f"Error during logout: {e}")
            QMessageBox.critical(self, 'Error', f'An error occurred during logout: {str(e)}')

    def handle_nav(self, idx):
        self.stack.setCurrentIndex(idx)
        if idx == 0:
            self.refresh_home()
        elif idx == 1:
            self.refresh_pending()
        elif idx == 2:
            self.refresh_owners()

    def create_home_page(self):
        page = QWidget()
        layout = QHBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setSpacing(15)
        left_layout.setContentsMargins(0, 0, 0, 0)

        header_container = QWidget()
        header_layout = QHBoxLayout(header_container)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(10)

        self.home_title = QLabel(f"  Overview - {datetime.now().strftime('%B %d, %Y')}")
        self.home_title.setStyleSheet(f"""
            color: {COLORS['dark']};
            font-family: 'Arial';
            font-size: 24px;
            font-weight: bold;
        """)
        header_layout.addWidget(self.home_title)

        header_layout.addStretch()

        home_refresh_btn = CSSKodigo.button("Refresh", 'success')
        home_refresh_btn.setIcon(QIcon("././Images/refresh.png"))
        home_refresh_btn.setIconSize(QSize(16, 16))
        home_refresh_btn.setFixedWidth(130)
        home_refresh_btn.setMinimumHeight(40)
        home_refresh_btn.clicked.connect(self.refresh_home)
        header_layout.addWidget(home_refresh_btn)

        left_layout.addWidget(header_container)

        cards_container = QWidget()
        cards_container.setFixedHeight(140)
        cards_layout = QHBoxLayout(cards_container)
        cards_layout.setSpacing(20)
        cards_layout.setContentsMargins(0, 0, 0, 0)

        self.appointments_card = InfoCard("Today's Appointments", 0, COLORS['primary'])
        self.pending_card = InfoCard("Pending Requests", 0, COLORS['accent'])

        cards_layout.addWidget(self.appointments_card)
        cards_layout.addWidget(self.pending_card)

        left_layout.addWidget(cards_container)
        left_layout.addStretch()

        apt_btn = QPushButton("REQUEST APPOINTMENT")
        apt_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['accent']};
                color: white;
                border: none;
                border-radius: 12px;
                padding: 8px;
                font-family: 'Arial';
                font-size: 16px;
                font-weight: bold;
            }}
            QPushButton:hover {{ background-color: {COLORS['accent_hover']}; }}
        """)
        apt_btn.setMinimumHeight(55)
        apt_btn.clicked.connect(self.show_request_appointment_dialog)
        left_layout.addWidget(apt_btn)
        left_layout.addStretch()

        right_panel = QFrame()
        right_panel.setFrameShape(QFrame.Shape.NoFrame)
        right_panel.setMinimumWidth(450)
        right_panel.setStyleSheet(f"""
            background-color: {COLORS['light']};
            border-radius: 12px;
            border: none;
        """)
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(20, 20, 20, 20)
        right_layout.setSpacing(12)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(4)
        shadow.setOffset(0, 1)
        right_panel.setGraphicsEffect(shadow)

        load_header = QHBoxLayout()

        load_title = QLabel("- - CLINICIAN LOAD")
        load_title.setStyleSheet(f"""
            color: {COLORS['dark']};
            font-family: 'HarmonyOS Sans SC';
            font-size: 18px;
            font-weight: bold;
        """)
        load_header.addWidget(load_title)
        load_header.addStretch()

        right_layout.addLayout(load_header)

        self.load_list = QVBoxLayout()
        self.load_list.setSpacing(10)
        right_layout.addLayout(self.load_list)
        right_layout.addStretch()

        layout.addWidget(left_panel, stretch=3)
        layout.addWidget(right_panel, stretch=2)

        return page

    def show_triage_image(self, parent_dialog=None):
        dialog = QDialog(self)
        dialog.setWindowTitle("Triage Chart")

        dialog.setFixedSize(650, 487)

        label = QLabel(dialog)
        label.setGeometry(0, 0, 650, 487)

        pixmap = QPixmap("././Images/triage.png")
        if not pixmap.isNull():
            scaled_pixmap = pixmap.scaled(650, 487,
                                          Qt.AspectRatioMode.KeepAspectRatio,
                                          Qt.TransformationMode.SmoothTransformation)
            label.setPixmap(scaled_pixmap)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        dialog.setModal(False)
        dialog.show()

        if parent_dialog:
            parent_dialog.raise_()

    def create_pending_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        header_container = QWidget()
        header_layout = QHBoxLayout(header_container)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(10)

        header = QLabel("Pending Requests")
        header.setFont(QFont("harmonyos sans sc", 24, QFont.Weight.Bold))
        header.setStyleSheet(f"color: {COLORS['dark']};")
        header_layout.addWidget(header)
        header_layout.addStretch()

        refresh_btn = self._create_action_button("Refresh", 'success')
        refresh_btn.setIcon(QIcon("././Images/refresh.png"))
        refresh_btn.setIconSize(QSize(16, 16))
        refresh_btn.setFixedWidth(110)
        refresh_btn.clicked.connect(self.refresh_pending)
        header_layout.addWidget(refresh_btn)

        layout.addWidget(header_container)

        table = QTableWidget()
        table.setColumnCount(6)
        table.setHorizontalHeaderLabels(["ID", "Creation Date", "Scheduled Date", "Owner Name", "Status", "View"])

        table.setStyleSheet(f"""
            QTableWidget {{
                background-color: {COLORS['light']};
                border: 2px solid {COLORS['light']};
                border-radius: 10px;
                gridline-color: {COLORS['gray']};
                font-size: 12px;
                color: {COLORS['dark']};
            }}
            QTableWidget::item {{

            }}
            QTableWidget::item:selected {{
                background-color: {COLORS['primary']};
                color: white;
            }}
            QTableWidget::item:alternate {{
                background-color: #F8F8F8;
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
        table.setGraphicsEffect(shadow)

        header = table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)  # ID
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)  # Creation Date
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)  # Scheduled Date
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)
        table.setColumnWidth(5, 120)

        table.verticalHeader().setVisible(False)
        table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        table.verticalHeader().setDefaultSectionSize(40)

        layout.addWidget(table)

        self.pending_table = table
        return page

    def populate_pending_table(self, table, requests):
        table.setRowCount(len(requests))

        for row, req in enumerate(requests):
            table.setRowHeight(row, 50)

            id_item = QTableWidgetItem(str(req.get('id', 'N/A')))
            id_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            id_item.setFont(QFont("harmonyos sans sc", 11))
            id_item.setForeground(QColor(COLORS['dark']))
            table.setItem(row, 0, id_item)

            creation_item = QTableWidgetItem(str(req.get('creation_Date', 'N/A')))
            creation_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            creation_item.setFont(QFont("harmonyos sans sc", 11))
            creation_item.setForeground(QColor(COLORS['dark']))
            table.setItem(row, 1, creation_item)

            scheduled_item = QTableWidgetItem(str(req.get('scheduled_Date', 'N/A')))
            scheduled_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            scheduled_item.setFont(QFont("harmonyos sans sc", 11))
            scheduled_item.setForeground(QColor(COLORS['dark']))
            table.setItem(row, 2, scheduled_item)

            owner_item = QTableWidgetItem(str(req.get('owner_name', 'N/A')))
            owner_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            owner_item.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Medium))
            owner_item.setForeground(QColor(COLORS['dark']))
            table.setItem(row, 3, owner_item)

            status = req['status'].upper()
            status_item = QTableWidgetItem(status)
            status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            status_item.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Bold))

            if status == 'PENDING':
                status_item.setForeground(QColor("#F6C544"))
            elif status == 'ACCEPTED':
                status_item.setForeground(QColor("#28A745"))
            elif status == 'SUCCESS':
                status_item.setForeground(QColor("#27AE60"))
            elif status == 'REJECTED':
                status_item.setForeground(QColor("#D63A3A"))
            elif status == 'FAILED':
                status_item.setForeground(QColor("#962828"))
            elif status == 'CANCELLED':
                status_item.setForeground(QColor("#7F8C8D"))
            else:
                status_item.setForeground(QColor(COLORS['dark']))

            table.setItem(row, 4, status_item)

            view_btn = QPushButton("View")
            view_btn.setFont(QFont("harmonyos sans sc", 10, QFont.Weight.Bold))
            view_btn.setMinimumSize(35, 30)
            view_btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {COLORS['primary']};
                    color: white;
                    border: none;
                    border-radius: 5px;
                    padding: 6px 12px;
                    font-weight: bold;
                }}
                QPushButton:hover {{
                    background-color: {COLORS['primary_hover']};
                }}
            """)
            view_btn.clicked.connect(lambda checked, r=req: self.show_request_details(r))

            btn_widget = QWidget()
            btn_layout = QHBoxLayout(btn_widget)
            btn_layout.setContentsMargins(15, 10, 15, 10)
            btn_layout.addStretch()
            btn_layout.addWidget(view_btn)
            btn_layout.addStretch()
            table.setCellWidget(row, 5, btn_widget)

    def create_patients_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        header_container = QWidget()
        header_layout = QHBoxLayout(header_container)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(10)

        header = QLabel("Patients (Owners)")
        header.setFont(QFont("harmonyos sans sc", 24, QFont.Weight.Bold))
        header.setStyleSheet(f"color: {COLORS['dark']};")
        header_layout.addWidget(header)
        header_layout.addStretch()

        refresh_btn = self._create_action_button("Refresh", 'success')
        refresh_btn.setIcon(QIcon("././Images/refresh.png"))
        refresh_btn.setIconSize(QSize(16, 16))
        refresh_btn.setFixedWidth(110)
        refresh_btn.clicked.connect(self.refresh_owners)
        header_layout.addWidget(refresh_btn)

        add_btn = self._create_action_button("Add Owner", 'accent')
        add_btn.setFixedWidth(130)
        add_btn.setMinimumHeight(40)
        add_btn.clicked.connect(self.show_add_owner_dialog)
        header_layout.addWidget(add_btn)

        layout.addWidget(header_container)

        table = QTableWidget()
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(["ID", "Owner Name", "Phone", "View"])

        table.setStyleSheet(f"""
            QTableWidget {{
                background-color: {COLORS['light']};
                border: 2px solid {COLORS['light']};
                border-radius: 10px;
                gridline-color: {COLORS['gray']};
                font-size: 12px;
                color: {COLORS['dark']};
            }}
            QTableWidget::item {{

            }}
            QTableWidget::item:selected {{
                background-color: {COLORS['primary']};
                color: white;
            }}
            QTableWidget::item:alternate {{
                background-color: #F8F8F8;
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
        table.setGraphicsEffect(shadow)

        header = table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        table.setColumnWidth(3, 150)

        table.verticalHeader().setVisible(False)
        table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        table.verticalHeader().setDefaultSectionSize(40)

        layout.addWidget(table)

        self.owners_table = table
        return page

    def populate_owners_table(self, table, owners):
        table.setRowCount(len(owners))

        for row, owner in enumerate(owners):
            table.setRowHeight(row, 50)

            id_item = QTableWidgetItem(str(owner['id']))
            id_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            id_item.setFont(QFont("harmonyos sans sc", 11))
            id_item.setForeground(QColor(COLORS['dark']))
            table.setItem(row, 0, id_item)

            name_item = QTableWidgetItem(str(owner['full_name']))
            name_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            name_item.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Medium))
            name_item.setForeground(QColor(COLORS['dark']))
            table.setItem(row, 1, name_item)

            phone_item = QTableWidgetItem(str(owner['phone']))
            phone_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            phone_item.setFont(QFont("harmonyos sans sc", 11))
            phone_item.setForeground(QColor(COLORS['dark']))
            table.setItem(row, 2, phone_item)

            view_btn = QPushButton("View")
            view_btn.setFont(QFont("harmonyos sans sc", 10, QFont.Weight.Bold))
            view_btn.setMinimumSize(35, 30)
            view_btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {COLORS['primary']};
                    color: white;
                    border: none;
                    border-radius: 5px;
                    padding: 6px 12px;
                    font-weight: bold;
                }}
                QPushButton:hover {{
                    background-color: {COLORS['primary_hover']};
                }}
            """)
            view_btn.clicked.connect(lambda checked, oid=owner['id']: self.show_owner_details(oid))

            btn_widget = QWidget()
            btn_layout = QHBoxLayout(btn_widget)
            btn_layout.addStretch()
            btn_layout.addWidget(view_btn)
            btn_layout.addStretch()
            table.setCellWidget(row, 3, btn_widget)

    def _create_action_button(self, text, type='primary'):
        btn = QPushButton(text)
        btn.setFont(QFont("harmonyos sans sc", 12, QFont.Weight.Bold))
        btn.setMinimumHeight(40)

        color_map = {
            'primary': (COLORS['primary'], COLORS['primary_hover'], 'white'),
            'success': (COLORS['success'], COLORS['success_hover'], 'white'),
            'cancel': (COLORS['gray'], COLORS['gray'], 'white'),
            'accent': (COLORS['accent'], COLORS['accent_hover'], 'white'),
            'danger': (COLORS['danger'], COLORS['danger_hover'], 'white'),
        }

        bg, hover, fg = color_map.get(type, color_map['primary'])
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {bg};
                color: {fg};
                border: none;
                border-radius: 4px;
                padding: 8px 16px;  
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {hover};
            }}
            QPushButton:pressed {{
                background-color: {bg};
                padding-top: 2px;
            }}
        """)
        return btn

    def show_request_details(self, request_data):
        data = self.controller.get_request_details(request_data['id'])
        if not data:
            QMessageBox.warning(self, "Error", "Could not load request details")
            return

        dialog = CSSKodigo.dialog("Request Details", 650, 700, self)
        dialog.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['light']};
                color: {COLORS['dark']};
            }}
        """)

        main_layout = QVBoxLayout(dialog)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        header_container = QFrame()
        header_container.setStyleSheet(f"""
            background-color: {COLORS['primary']};
            border: none;
            border-top-left-radius: 8px;
            border-top-right-radius: 8px;
        """)
        header_layout = QVBoxLayout(header_container)
        header_layout.setContentsMargins(30, 25, 30, 25)

        title = QLabel("Appointment Request Details")
        title.setFont(QFont("harmonyos sans sc", 20, QFont.Weight.Bold))
        title.setStyleSheet(f"color: white; margin-bottom: 10px;")
        header_layout.addWidget(title)

        status = data.get('status', 'N/A').upper()
        status_color = COLORS['accent'] if status == 'PENDING' else COLORS['success'] if status == 'ACCEPTED' else \
        COLORS['danger']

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

        main_layout.addWidget(header_container)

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
            ("Creation Date", data.get('creation_Date', 'N/A')),
            ("Scheduled Date", data.get('scheduled_Date', 'N/A')),
            ("Priority", data.get('triage_priority', 'N/A')),
        ]

        for label, value in appt_details:
            label_widget = QLabel(label + ":")
            label_widget.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Medium))
            label_widget.setStyleSheet(f"color: {COLORS['dark']}; min-width: 140px;")

            value_widget = QLabel(str(value))
            value_widget.setFont(QFont("harmonyos sans sc", 11))
            value_widget.setStyleSheet(f"color: {COLORS['dark']};")

            appt_layout.addRow(label_widget, value_widget)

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
            ("Owner Name", data.get('owner_name', 'N/A')),
            ("Owner Phone", data.get('owner_phone', 'N/A')),
            ("Pet Name", data.get('pet_name', 'N/A')),
            ("Species/Breed", f"{data.get('pet_species', 'N/A')} / {data.get('pet_breed', 'N/A')}"),
            ("Pet Gender", data.get('pet_gender', 'N/A')),
        ]

        for label, value in owner_details:
            label_widget = QLabel(label + ":")
            label_widget.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Medium))
            label_widget.setStyleSheet(f"color: {COLORS['dark']}; min-width: 140px;")

            value_widget = QLabel(str(value))
            value_widget.setFont(QFont("harmonyos sans sc", 11))
            value_widget.setStyleSheet(f"color: {COLORS['dark']};")
            value_widget.setWordWrap(True)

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
            ("Receptionist", data.get('receptionist_name', 'N/A')),
            ("Clinician", data.get('clinician_name', 'N/A')),
            ("Specialization", data.get('clinician_specialization', 'N/A')),
            ("Consultation Fee", f"${data.get('consultation_fee', 'N/A')}"),
        ]

        for label, value in staff_details:
            label_widget = QLabel(label + ":")
            label_widget.setFont(QFont("harmonyos sans sc", 11, QFont.Weight.Medium))
            label_widget.setStyleSheet(f"color: {COLORS['dark']}; min-width: 140px;")

            value_widget = QLabel(str(value))
            value_widget.setFont(QFont("harmonyos sans sc", 11))
            value_widget.setStyleSheet(f"color: {COLORS['dark']};")

            staff_layout.addRow(label_widget, value_widget)

        content_layout.addWidget(staff_group)

        concern_group = QGroupBox("Concern Description")
        concern_group.setStyleSheet(f"""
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

        concern_layout = QVBoxLayout(concern_group)
        concern_text = QTextEdit()
        concern_text.setPlainText(data.get('concern', 'No concern provided'))
        concern_text.setReadOnly(True)
        concern_text.setMaximumHeight(100)
        concern_text.setStyleSheet(f"""
            font-family: 'HarmonyOS Sans SC'; 
            font-size: 11px;
            border: 1px solid #E0E0E0;
            border-radius: 4px;
            padding: 8px;
            background-color: white;
        """)
        concern_layout.addWidget(concern_text)

        content_layout.addWidget(concern_group)
        content_layout.addStretch()

        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)

        if data.get('status', '').lower() == 'pending':
            buttons_container = QFrame()
            buttons_container.setStyleSheet(f"""
                background-color: {COLORS['light']};
                border-top: 1px solid #E0E0E0;
                padding: 20px;
            """)
            buttons_layout = QHBoxLayout(buttons_container)
            buttons_layout.setContentsMargins(20, 10, 20, 10)

            accept_btn = self._create_action_button("Confirm Appointment", 'success')
            accept_btn.setMinimumHeight(45)
            accept_btn.clicked.connect(lambda: self.handle_appointment_action(dialog, data['id'], 'success'))

            cancel_btn = self._create_action_button("Cancel Appointment", 'danger')
            cancel_btn.setMinimumHeight(45)
            cancel_btn.clicked.connect(lambda: self.handle_appointment_action(dialog, data['id'], 'failed'))

            close_btn = self._create_action_button("Close", 'cancel')
            close_btn.setMinimumHeight(45)
            close_btn.clicked.connect(dialog.close)

            buttons_layout.addWidget(accept_btn)
            buttons_layout.addWidget(cancel_btn)
            buttons_layout.addStretch()
            buttons_layout.addWidget(close_btn)

            main_layout.addWidget(buttons_container)
        else:
            buttons_container = QFrame()
            buttons_container.setStyleSheet(f"""
                background-color: {COLORS['light']};
                border-top: 1px solid #E0E0E0;
                padding: 20px;
            """)
            buttons_layout = QHBoxLayout(buttons_container)
            buttons_layout.setContentsMargins(20, 10, 20, 10)

            close_btn = self._create_action_button("Close", 'primary')
            close_btn.setMinimumHeight(45)
            close_btn.clicked.connect(dialog.close)

            buttons_layout.addStretch()
            buttons_layout.addWidget(close_btn)
            buttons_layout.addStretch()

            main_layout.addWidget(buttons_container)

        dialog.exec()

    def handle_appointment_action(self, dialog, appointment_id, action):
        appointment_data = self.controller.get_request_details(appointment_id)
        if not appointment_data:
            QMessageBox.warning(dialog, "Error", "Could not retrieve appointment details.")
            return

        scheduled_date = appointment_data.get('scheduled_Date')
        current_date = date.today()

        if action == 'success':
            if scheduled_date != current_date:
                QMessageBox.warning(
                    dialog,
                    "Cannot Accept Appointment",
                    f"Appointment can only be accepted on its scheduled date.\n\n"
                    f"Scheduled Date: {scheduled_date}\n"
                    f"Today's Date: {current_date}\n\n"
                    f"You can only accept appointments on the day they are scheduled.",
                    QMessageBox.StandardButton.Ok
                )
                return

            msg = "Are you sure you want to mark this appointment as successful?\nThis confirms the client has shown up."
            status = 'success'
        else:
            msg = "Are you sure you want to cancel this appointment?\nThis will mark it as failed."
            status = 'failed'

        reply = QMessageBox.question(
            dialog,
            "Confirm Action",
            msg,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            success = self.controller.update_appointment_status(appointment_id, status)
            if success:
                QMessageBox.information(dialog, "Success", f"Appointment marked as {status}")
                dialog.accept()
                self.refresh_pending()
            else:
                QMessageBox.warning(dialog, "Error", "Failed to update appointment status.")

    def refresh_pending(self):
        if not hasattr(self, 'pending_table'):
            return

        requests = self.controller.refresh_pending_requests()
        self.populate_pending_table(self.pending_table, requests)
        self.refresh_home()

    def refresh_owners(self):
        if not hasattr(self, 'owners_table'):
            return
        owners = self.controller.get_all_owners()
        self.populate_owners_table(self.owners_table, owners)

    def refresh_home(self):
        counts = self.controller.get_daily_counts(date.today())
        if hasattr(self, 'appointments_card'):
            self.appointments_card.update_value(counts.get('appointments', 0))
        if hasattr(self, 'pending_card'):
            self.pending_card.update_value(counts.get('pending', 0))

        if hasattr(self, 'home_title_label'):
            self.home_title_label.setText(f"  Overview - {datetime.now().strftime('%B %d, %Y')}")

        if hasattr(self, 'load_list'):
            while self.load_list.count():
                item = self.load_list.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()

            loads = self.controller.get_clinician_loads_for_date(date.today())

            clinicians_with_appointments = [entry for entry in loads if entry.get('count', 0) > 0]

            if not clinicians_with_appointments:
                message = QLabel("No sessions assigned\n to clinicians today")
                message.setAlignment(Qt.AlignmentFlag.AlignCenter)
                font_family, size, weight = FONTS['header']
                message.setFont(QFont(font_family, size, weight))
                message.setStyleSheet(f"color: {COLORS['accent']}; padding: 20px;")
                self.load_list.addWidget(message)
            else:
                for entry in clinicians_with_appointments:
                    row = self._build_load_row(entry)
                    self.load_list.addWidget(row)

    def _build_load_row(self, entry):
        row_widget = QWidget()
        layout = QHBoxLayout(row_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)

        name_lbl = QLabel(f"{entry.get('name', 'N/A')}")
        font_family, size, weight = FONTS['body_bold']
        name_lbl.setFont(QFont(font_family, size, weight))
        name_lbl.setStyleSheet(f"color: {COLORS['dark']}; min-width: 120px;")
        layout.addWidget(name_lbl)

        bar = QProgressBar()
        bar.setTextVisible(False)
        bar.setFixedHeight(12)
        bar.setMinimumWidth(180)

        max_load = 8
        value = min(entry.get('count', 0), max_load)
        bar.setRange(0, max_load)
        bar.setValue(value)

        load_count = entry.get('count', 0)
        if load_count >= 8:
            bar_color = COLORS['danger']
        elif load_count >= 5:
            bar_color = COLORS['accent']
        else:
            bar_color = COLORS['success']

        bar.setStyleSheet(f"""
            QProgressBar {{
                background: #F0F0F0;
                border: none;
                border-radius: 6px;
            }}
            QProgressBar::chunk {{
                background-color: {bar_color};
                border-radius: 6px;
            }}
        """)
        layout.addWidget(bar, stretch=1)

        count_lbl = QLabel(f"{entry.get('count', 0)}")
        font_family, size, weight = FONTS['body_light']
        count_lbl.setFont(QFont(font_family, size, weight))
        count_lbl.setStyleSheet(f"color: {COLORS['accent']}; min-width: 50px;")
        layout.addWidget(count_lbl)

        return row_widget

    def show_owner_details(self, owner_id):
        data = self.controller.get_owner_details(owner_id)
        if not data:
            QMessageBox.warning(self, "Error", "Could not load owner details")
            return

        dialog = CSSKodigo.dialog("Owner Details", 750, 700, self)
        main_layout = QVBoxLayout(dialog)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        header_container = QFrame()
        header_container.setStyleSheet(f"""
            background-color: {COLORS['primary']};
            border: none;
        """)
        header_layout = QVBoxLayout(header_container)
        header_layout.setContentsMargins(30, 25, 30, 25)

        name_label = QLabel(data['full_name'])
        name_label.setStyleSheet(f"""
            color: {COLORS['light']}; 
            margin-bottom: 5px; 
            border: none;
            font-family: 'HarmonyOS Sans SC';
            font-size: 24px;
            font-weight: bold;
        """)
        header_layout.addWidget(name_label)

        info_container = QWidget()
        info_layout = QHBoxLayout(info_container)
        info_layout.setContentsMargins(0, 0, 0, 0)
        info_layout.setSpacing(20)

        id_label = QLabel(f"ID: {data['id']}")
        id_label.setStyleSheet(f"""
            background-color: {COLORS['primary_hover']};
            color: {COLORS['light']};
            padding: 6px 12px;
            border-radius: 6px;
            font-family: 'HarmonyOS Sans SC';
            font-size: 12px;
            font-weight: bold;
        """)

        phone_label = QLabel(f"Phone: {data['phone']}")
        phone_label.setStyleSheet(f"""
            background-color: {COLORS['primary_hover']};
            color: {COLORS['light']};
            padding: 6px 12px;
            border-radius: 6px;
            font-family: 'HarmonyOS Sans SC';
            font-size: 12px;
            font-weight: bold;
        """)

        info_layout.addWidget(id_label)
        info_layout.addWidget(phone_label)
        info_layout.addStretch()

        header_layout.addWidget(info_container)
        main_layout.addWidget(header_container)

        content_container = QFrame()
        content_container.setStyleSheet(f"""
            background-color: {COLORS['light']};
            border: none;
        """)
        content_layout = QVBoxLayout(content_container)
        content_layout.setContentsMargins(30, 30, 30, 30)
        content_layout.setSpacing(20)

        pets_header = QLabel("Pets")
        pets_header.setStyleSheet(f"""
            color: {COLORS['primary']}; 
            margin-bottom: 10px;
            font-family: 'HarmonyOS Sans SC';
            font-size: 18px;
            font-weight: bold;
        """)
        content_layout.addWidget(pets_header)

        if data['pets']:
            pets_table = QTableWidget()
            pets_table.setColumnCount(5)
            pets_table.setHorizontalHeaderLabels(["ID", "Name", "Species", "Breed", "Gender"])
            pets_table.setRowCount(len(data['pets']))

            pets_table.setStyleSheet(f"""
                QTableWidget {{
                    border: none;
                    background-color: white;
                    gridline-color: #E0E0E0;
                    border-radius: 8px;
                    font-family: 'HarmonyOS Sans SC';
                    font-size: 11px;
                }}
                QTableWidget::item {{
                    padding: 8px;
                    color: {COLORS['dark']};
                    background-color: white;
                }}
                QTableWidget::item:selected {{
                    background-color: {COLORS['primary']};
                    color: white;
                }}
                QTableWidget::item:alternate {{
                    background-color: #F8F8F8;
                }}
                QTableWidget::item:hover {{
                    background-color: white;
                }}
                QHeaderView::section {{
                    background-color: {COLORS['accent']};
                    color: white;
                    padding: 10px;
                    border: none;
                    font-family: 'Arial';
                    font-weight: bold;
                    font-size: 11px;
                }}
                QHeaderView::section:hover {{
                    background-color: {COLORS['accent']};
                }}
            """)
            pets_table.verticalHeader().setVisible(False)
            pets_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            pets_table.setAlternatingRowColors(True)

            pets_table.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
            pets_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectItems)
            pets_table.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            pets_table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

            for row, pet in enumerate(data['pets']):
                for col, key in enumerate(['id', 'pet_name', 'species', 'breed', 'gender']):
                    item = QTableWidgetItem(str(pet[key] if pet[key] else 'N/A'))
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                    item.setFont(QFont('HarmonyOS Sans SC', 11))
                    pets_table.setItem(row, col, item)

            content_layout.addWidget(pets_table)
        else:
            no_pets_label = QLabel("No pets registered for this owner")
            no_pets_label.setStyleSheet(f"""
                color: {COLORS['gray']};
                padding: 20px;
                background-color: white;
                border-radius: 8px;
                text-align: center;
                font-family: 'HarmonyOS Sans SC';
                font-size: 12px;
            """)
            content_layout.addWidget(no_pets_label)

        btn_container = QFrame()
        btn_container.setStyleSheet("background-color: transparent;")
        btn_layout = QHBoxLayout(btn_container)
        btn_layout.setContentsMargins(0, 0, 0, 0)
        btn_layout.setSpacing(15)

        add_pet_btn = self._create_action_button("+ Add Pet", 'accent')
        add_pet_btn.clicked.connect(lambda: self.show_add_pet_dialog(owner_id, dialog))

        close_btn = self._create_action_button("Close", 'cancel')
        close_btn.clicked.connect(dialog.close)

        btn_layout.addStretch()
        btn_layout.addWidget(add_pet_btn)
        btn_layout.addWidget(close_btn)
        btn_layout.addStretch()

        content_layout.addWidget(btn_container)
        main_layout.addWidget(content_container)

        dialog.exec()

    def show_add_owner_dialog(self):
        dialog = CSSKodigo.dialog("Add New Owner", 500, 500, self)

        layout = QVBoxLayout(dialog)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        title = QLabel("Add New Owner")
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

        self.fname_edit = self._create_admin_style_line_edit("First Name")
        self.mname_edit = self._create_admin_style_line_edit("Middle Name (Optional)")
        self.lname_edit = self._create_admin_style_line_edit("Last Name")
        self.phone_edit = self._create_admin_style_line_edit("Contact Number")

        form_layout.addRow(self._create_admin_style_label("First Name*:"), self.fname_edit)
        form_layout.addRow(self._create_admin_style_label("Middle Name:"), self.mname_edit)
        form_layout.addRow(self._create_admin_style_label("Last Name*:"), self.lname_edit)
        form_layout.addRow(self._create_admin_style_label("Phone Number*:"), self.phone_edit)

        layout.addWidget(form_container)
        layout.addStretch()

        button_layout = QHBoxLayout()
        button_layout.addStretch()

        cancel_btn = self._create_admin_style_button("Cancel", 'cancel')
        cancel_btn.clicked.connect(dialog.close)

        add_btn = self._create_admin_style_button("Add Owner", 'accent')

        def add_owner():
            success, msg = self.controller.add_owner(
                self.fname_edit.text(),
                self.mname_edit.text(),
                self.lname_edit.text(),
                self.phone_edit.text()
            )
            if success:
                QMessageBox.information(dialog, "Success", msg)
                dialog.accept()
                self.refresh_owners()
            else:
                QMessageBox.warning(dialog, "Error", msg)

        add_btn.clicked.connect(add_owner)

        button_layout.addWidget(cancel_btn)
        button_layout.addWidget(add_btn)
        layout.addLayout(button_layout)

        dialog.exec()

    def _create_admin_style_label(self, text):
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

    def _create_admin_style_line_edit(self, placeholder):
        edit = QLineEdit()
        edit.setPlaceholderText(placeholder)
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

    def _create_admin_style_button(self, text, type='primary'):
        btn = QPushButton(text)
        font_family, size, weight = FONTS['button_normal']
        btn.setFont(QFont(font_family, size, weight))
        btn.setMinimumHeight(40)

        color_map = {
            'primary': (COLORS['primary'], COLORS['primary_hover'], 'white'),
            'success': (COLORS['success'], COLORS['success_hover'], 'white'),
            'cancel': (COLORS['gray'], COLORS['gray'], 'white'),
            'accent': (COLORS['accent'], COLORS['accent_hover'], 'white'),
            'danger': (COLORS['danger'], COLORS['danger_hover'], 'white'),
        }

        bg, hover, fg = color_map.get(type, color_map['primary'])
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {bg};
                color: {fg};
                border: none;
                border-radius: 6px;
                padding: 0 20px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {hover};
            }}
            QPushButton:pressed {{
                background-color: {bg};
                padding-top: 2px;
            }}
        """)
        return btn

    def _create_form_label(self, text):
        label = QLabel(text)
        font_family, size, weight = FONTS['body_bold']
        label.setFont(QFont(font_family, size, weight))
        label.setStyleSheet(f"color: {COLORS['dark']}; min-width: 120px; border: none;")
        return label

    def _create_action_button(self, text, type='primary'):
        btn = QPushButton(text)
        font_family, size, weight = FONTS['button_normal']
        btn.setFont(QFont(font_family, size, weight))
        btn.setMinimumHeight(40)

        color_map = {
            'primary': (COLORS['primary'], COLORS['primary_hover'], 'white'),
            'success': (COLORS['success'], COLORS['success_hover'], 'white'),
            'cancel': (COLORS['cancel'], COLORS['cancel_hover'], 'white'),
            'accent': (COLORS['accent'], COLORS['accent_hover'], 'white'),
            'danger': (COLORS['danger'], COLORS['danger_hover'], 'white'),
        }

        bg, hover, fg = color_map.get(type, color_map['primary'])
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {bg};
                color: {fg};
                border: none;
                border-radius: 8px;
                padding: 0 20px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {hover};
            }}
            QPushButton:pressed {{
                background-color: {bg};
                padding-top: 2px;
            }}
        """)
        return btn

    def show_add_pet_dialog(self, owner_id, parent_dialog=None):
        dialog = CSSKodigo.dialog("Add Pet", 400, 400, self)
        layout = QVBoxLayout(dialog)

        form = QFormLayout()
        pet_name = QLineEdit()
        pet_name.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px;")

        species = QLineEdit()
        species.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px;")

        breed = QLineEdit()
        breed.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px;")

        dob = QDateEdit()
        dob.setCalendarPopup(True)
        dob.setDate(QDate.currentDate())
        dob.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px;")

        gender = QComboBox()
        gender.addItems(["Male", "Female", "Unknown"])
        gender.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px;")

        form.addRow(self._create_form_label("Pet Name:"), pet_name)
        form.addRow(self._create_form_label("Species:"), species)
        form.addRow(self._create_form_label("Breed:"), breed)
        form.addRow(self._create_form_label("Date of Birth:"), dob)
        form.addRow(self._create_form_label("Gender:"), gender)

        layout.addLayout(form)

        btn_layout = QHBoxLayout()
        cancel = CSSKodigo.button("Cancel", 'cancel')
        cancel.clicked.connect(dialog.close)

        add = CSSKodigo.button("Add", 'accent')

        def add_pet():
            success, msg = self.controller.add_pet(
                owner_id, pet_name.text(), species.text(),
                breed.text(), dob.date().toPyDate(), gender.currentText()
            )
            if success:
                QMessageBox.information(dialog, "Success", msg)
                dialog.accept()
                if parent_dialog:
                    parent_dialog.accept()
                    self.show_owner_details(owner_id)
            else:
                QMessageBox.warning(dialog, "Error", msg)

        add.clicked.connect(add_pet)

        btn_layout.addWidget(cancel)
        btn_layout.addWidget(add)
        layout.addLayout(btn_layout)

        dialog.exec()

    def show_request_appointment_dialog(self):
        dialog = CSSKodigo.dialog("Request Appointment", 600, 750, self)
        layout = QVBoxLayout(dialog)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(20)

        title = QLabel("Request Appointment")
        title.setFont(QFont("harmonyos sans sc", 18, QFont.Weight.Bold))
        title.setStyleSheet(f"""
            color: {COLORS['dark']} !important; 
            margin-bottom: 10px !important;
            font-size: 18px !important;
            font-weight: bold !important;
        """)
        layout.addWidget(title)

        form_container = QFrame()
        form_container.setStyleSheet(f"""
            background-color: white;
            border-radius: 8px;
            border: 1px solid #E0E0E0;
            color: {COLORS['dark']};
        """)
        form_layout = QVBoxLayout(form_container)
        form_layout.setContentsMargins(20, 20, 20, 20)
        form_layout.setSpacing(15)

        form = QFormLayout()
        form.setVerticalSpacing(12)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)

        owner_combo = QComboBox()
        owner_combo.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px; color: {COLORS['dark']};")
        owners = self.controller.get_all_owners()
        owner_combo.addItem("-- Select Owner --", None)
        for owner in owners:
            owner_combo.addItem(owner['full_name'], owner['id'])

        owner_label = self._create_form_label("Owner:")
        form.addRow(owner_label, owner_combo)

        pet_combo = QComboBox()
        pet_combo.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px; color: {COLORS['dark']};")
        pet_combo.setEnabled(False)

        pet_label = self._create_form_label("Pet:")
        form.addRow(pet_label, pet_combo)

        def on_owner_changed():
            owner_id = owner_combo.currentData()
            pet_combo.clear()
            if owner_id:
                pet_combo.addItem("-- Select Pet --", None)
                pet_options = self.controller.get_pet_options(owner_id)
                for pet in pet_options:
                    pet_combo.addItem(pet['label'], pet['id'])
                pet_combo.setEnabled(True)
            else:
                pet_combo.setEnabled(False)

        owner_combo.currentIndexChanged.connect(on_owner_changed)

        date_edit = QDateEdit()
        date_edit.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px; color: {COLORS['dark']};")
        date_edit.setCalendarPopup(True)
        date_edit.setDate(QDate.currentDate())
        date_edit.setMinimumDate(QDate.currentDate())
        date_edit.setDisplayFormat("MM/dd/yyyy")

        date_label = self._create_form_label("Date:")
        form.addRow(date_label, date_edit)

        timeblock = QComboBox()
        timeblock.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px; color: {COLORS['dark']};")
        timeblocks = self.controller.get_timeblocks()
        timeblock.addItem("-- Select Time --", None)
        for tb in timeblocks:
            timeblock.addItem(tb['display_name'], tb['time_block'])

        time_label = self._create_form_label("Time Block:")
        form.addRow(time_label, timeblock)

        clinician = QComboBox()
        clinician.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px; color: {COLORS['dark']};")
        clinician.setEnabled(False)

        clinician_label = self._create_form_label("Clinician:")
        form.addRow(clinician_label, clinician)

        triage_combo = QComboBox()
        triage_combo.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px; color: {COLORS['dark']};")
        levels = self.controller.get_all_triage_levels()
        triage_combo.addItem("-- Select Priority --", None)
        for lvl in levels:
            triage_combo.addItem(lvl['priority'], lvl['id'])

        triage_label = self._create_form_label("Priority:")
        form.addRow(triage_label, triage_combo)

        triage_lookup_btn = CSSKodigo.button("TRIAGE LOOKUP", 'accent')
        triage_lookup_btn.setFixedWidth(140)
        triage_lookup_btn.clicked.connect(self.show_triage_image)

        btn_container = QHBoxLayout()
        btn_container.addStretch()
        btn_container.addWidget(triage_lookup_btn)
        btn_container.addStretch()
        form.addRow(btn_container)

        concern = QTextEdit()
        concern.setStyleSheet(f"font-family: 'HarmonyOS Sans SC'; font-size: 11px; color: {COLORS['dark']};")
        concern.setPlaceholderText("Enter concern description...")
        concern.setMaximumHeight(100)
        concern.setMinimumHeight(80)

        concern_label = self._create_form_label("Concern:")
        form.addRow(concern_label, concern)

        form_layout.addLayout(form)
        layout.addWidget(form_container)

        load_container = QFrame()
        load_container.setVisible(False)
        load_container.setStyleSheet(f"""
            background-color: {COLORS['light']};
            border-radius: 6px;
            border: 1px solid #E0E0E0;
            padding: 10px;
            color: {COLORS['dark']};
        """)
        load_layout = QVBoxLayout(load_container)
        load_layout.setContentsMargins(10, 10, 10, 10)
        load_layout.setSpacing(4)

        load_header = QLabel("Clinician Load")
        font_family, size, weight = FONTS['body_bold']
        load_header.setFont(QFont(font_family, size, weight))
        load_header.setStyleSheet(f"color: {COLORS['dark']}; margin-bottom: 5px; border: none;")
        load_layout.addWidget(load_header)

        load_content = QVBoxLayout()
        load_content.setSpacing(4)
        load_layout.addLayout(load_content)

        layout.addWidget(load_container)

        def refresh_clinicians():
            tb = timeblock.currentData()
            scheduled_date = date_edit.date().toPyDate() if date_edit.date() else None

            if tb:
                clinician.clear()
                clinician.addItem("-- Select Clinician --", None)
                options, _ = self.controller.get_clinicians_with_load(tb, scheduled_date)

                while load_content.count():
                    item = load_content.takeAt(0)
                    if item.widget():
                        item.widget().deleteLater()

                if options:
                    for opt in options:
                        is_active = opt.get('is_active', True)
                        is_fully_booked = opt.get('load', 0) >= 8

                        if not is_active:
                            display_text = f"{opt['name']} - {opt['specialization']} [INACTIVE]"
                            clinician.addItem(display_text, opt['id'])

                            index = clinician.count() - 1
                            clinician.model().item(index).setEnabled(False)
                        elif is_fully_booked:
                            display_text = f"{opt['name']} - {opt['specialization']} [FULLY BOOKED]"
                            clinician.addItem(display_text, opt['id'])

                            index = clinician.count() - 1
                            clinician.model().item(index).setEnabled(False)
                        else:
                            display_text = f"{opt['name']} - {opt['specialization']}"
                            clinician.addItem(display_text, opt['id'])

                        load_row = QWidget()
                        row_layout = QHBoxLayout(load_row)
                        row_layout.setContentsMargins(0, 0, 0, 0)
                        row_layout.setSpacing(8)

                        name_lbl = QLabel(f"{opt.get('name', 'N/A')}")
                        font_family, size, weight = FONTS['body']
                        name_lbl.setFont(QFont(font_family, size, weight))

                        load_count = opt.get('load', 0)
                        if not is_active:
                            color = COLORS['gray']
                            status_text = "INACTIVE"
                        elif load_count >= 8:
                            color = COLORS['danger']
                            status_text = "FULL"
                        elif load_count >= 5:
                            color = COLORS['accent']
                            status_text = "BUSY"
                        else:
                            color = COLORS['success']
                            status_text = "AVAILABLE"

                        name_lbl.setStyleSheet(f"color: {color}; font-size: 10px; font-weight: bold; border: none;")
                        row_layout.addWidget(name_lbl, stretch=1)

                        if is_active:
                            bar = QProgressBar()
                            bar.setTextVisible(False)
                            bar.setFixedHeight(8)
                            bar.setRange(0, 8)
                            bar.setValue(min(load_count, 8))

                            if load_count >= 8:
                                bar_color = COLORS['danger']
                            elif load_count >= 5:
                                bar_color = COLORS['accent']
                            else:
                                bar_color = COLORS['success']

                            bar.setStyleSheet(f"""
                                QProgressBar {{
                                    background: #F0F0F0;
                                    border: none;
                                    border-radius: 4px;
                                    margin: 0px;
                                }}
                                QProgressBar::chunk {{
                                    background-color: {bar_color};
                                    border-radius: 4px;
                                }}
                            """)
                            row_layout.addWidget(bar, stretch=2)

                            count_lbl = QLabel(f"{load_count}/8")
                        else:
                            placeholder = QWidget()
                            placeholder.setFixedHeight(8)
                            placeholder.setStyleSheet(f"background-color: #F0F0F0; border-radius: 4px; border: none;")
                            row_layout.addWidget(placeholder, stretch=2)

                            count_lbl = QLabel("INACTIVE")

                        count_lbl.setFont(QFont(font_family, size, weight))
                        count_lbl.setStyleSheet(f"color: {color}; font-size: 10px; font-weight: bold; border: none;")
                        row_layout.addWidget(count_lbl)

                        load_content.addWidget(load_row)

                    load_container.setVisible(True)
                    clinician.setEnabled(True)
                else:
                    load_container.setVisible(False)
                    clinician.setEnabled(False)
            else:
                clinician.clear()
                load_container.setVisible(False)
                clinician.setEnabled(False)

        timeblock.currentIndexChanged.connect(refresh_clinicians)
        date_edit.dateChanged.connect(lambda: refresh_clinicians() if timeblock.currentData() else None)

        btn_container = QWidget()
        btn_layout = QHBoxLayout(btn_container)
        btn_layout.setContentsMargins(0, 0, 0, 0)
        btn_layout.setSpacing(15)

        cancel_btn = CSSKodigo.button("Cancel", 'cancel')
        cancel_btn.setMinimumHeight(40)
        cancel_btn.clicked.connect(dialog.close)

        submit_btn = CSSKodigo.button("Submit Request", 'primary')
        submit_btn.setMinimumHeight(40)

        def submit_appointment():
            if not owner_combo.currentData():
                QMessageBox.warning(dialog, "Validation Error", "Please select an owner")
                return
            if not pet_combo.currentData():
                QMessageBox.warning(dialog, "Validation Error", "Please select a pet")
                return
            if not clinician.currentData():
                QMessageBox.warning(dialog, "Validation Error", "Please select a clinician")
                return
            if not triage_combo.currentData():
                QMessageBox.warning(dialog, "Validation Error", "Please select a priority level")
                return

            concern_text = concern.toPlainText().strip()
            if not concern_text:
                QMessageBox.warning(dialog, "Validation Error", "Please enter a concern description")
                return

            selected_clinician_id = clinician.currentData()
            selected_index = clinician.currentIndex()

            if selected_clinician_id:
                model_item = clinician.model().item(selected_index)
                if model_item and not model_item.isEnabled():
                    QMessageBox.warning(
                        dialog,
                        "Clinician Fully Booked",
                        "This clinician is fully booked for the selected date/time.\nPlease select another clinician.",
                        QMessageBox.StandardButton.Ok
                    )
                    return

            selected_pet_index = pet_combo.currentIndex()
            selected_pet_name = pet_combo.currentText() if selected_pet_index > 0 else "Selected Pet"
            receptionist_id = self.controller.receptionist_id

            payload = {
                'owner_id': owner_combo.currentData(),
                'pet_id': pet_combo.currentData(),
                'clinician_id': clinician.currentData(),
                'triage_id': triage_combo.currentData(),
                'concern': concern_text,
                'scheduled_date': date_edit.date().toPyDate(),
            }

            success, msg = self.controller.create_appointment(
                receptionist_id,
                payload['clinician_id'],
                payload['owner_id'],
                payload['pet_id'],
                payload['triage_id'],
                payload['concern'],
                payload['scheduled_date']
            )

            if success:
                QMessageBox.information(dialog, "Success", msg)
                dialog.accept()
                self.refresh_pending()
            else:
                if "already has a pending or accepted appointment" in msg:
                    QMessageBox.warning(
                        dialog,
                        "Duplicate Appointment",
                        f"{msg}\n\nPlease:\n1. Check the pet's existing appointments\n2. Choose a different date\n3. Or contact the owner if this is urgent.",
                        QMessageBox.StandardButton.Ok
                    )
                else:
                    QMessageBox.warning(dialog, "Error", msg)

        submit_btn.clicked.connect(submit_appointment)

        btn_layout.addStretch()
        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(submit_btn)
        btn_layout.addStretch()

        layout.addWidget(btn_container)

        dialog.exec()
