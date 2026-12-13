
APP_STYLE = """
/* ================= GENERAL ================= */

QMainWindow {
    background-color: #F4F0E8;
}

QWidget {
    color: #202523;
    font-family: Segoe UI;
    font-size: 10pt;
}

/* ================= HEADER ================= */

QLabel#title {
    font-size: 23pt;
    font-weight: bold;
    color: #202523;
}

QLabel#subtitle {
    font-size: 10pt;
    color: #8A8580;
}

/* ================= GROUP BOXES ================= */

QGroupBox {
    background-color: #FFFFFF;
    border: 1px solid #DDD8CF;
    border-radius: 10px;
    margin-top: 14px;
    padding: 15px;
    font-weight: bold;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 12px;
    padding: 0 6px;
    color: #202523;
}

/* ================= BUTTONS ================= */

QPushButton {
    background-color: #E8E4DC;
    color: #202523;
    border: 1px solid transparent;
    border-radius: 7px;
    padding: 9px 14px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #DCD7CC;
    border: 1px solid #C9C2B5;
}

QPushButton:pressed {
    background-color: #CEC8BC;
}

QPushButton:disabled {
    background-color: #EFEEEA;
    color: #A5A19A;
}

/* Run Simulation Button */

QPushButton#runButton {
    background-color: #7E927D;
    color: white;
    border: none;
    padding: 12px;
    font-size: 11pt;
    font-weight: bold;
}

QPushButton#runButton:hover {
    background-color: #687D68;
}

QPushButton#runButton:pressed {
    background-color: #566B56;
}

/* ================= TABLES ================= */

QTableWidget {
    background-color: white;
    alternate-background-color: #F8F6F1;
    border: 1px solid #E3DED5;
    border-radius: 6px;
    gridline-color: #EAE6DE;
    selection-background-color: #7E927D;
    selection-color: white;
}

QTableWidget::item {
    padding: 6px;
}

QTableWidget::item:selected {
    background-color: #7E927D;
    color: white;
}

/* Table Headers */

QHeaderView::section {
    background-color: #EAE6DE;
    color: #202523;
    padding: 9px;
    border: none;
    font-weight: bold;
}

/* ================= RESULTS ================= */

QLabel {
    background-color: transparent;
}

/* ================= EVENT LOG ================= */

QTextEdit {
    background-color: #FAF9F6;
    border: 1px solid #E3DED5;
    border-radius: 6px;
    padding: 10px;
    selection-background-color: #7E927D;
    selection-color: white;
}

/* ================= INPUT FIELDS ================= */

QLineEdit {
    background-color: #FFFFFF;
    border: 1px solid #DDD8CF;
    border-radius: 6px;
    padding: 7px;
}

QLineEdit:focus {
    border: 1px solid #7E927D;
}

/* ================= SCROLLBARS ================= */

QScrollBar:vertical {
    background-color: #F4F0E8;
    width: 10px;
    margin: 2px;
}

QScrollBar::handle:vertical {
    background-color: #C9C2B5;
    border-radius: 5px;
    min-height: 25px;
}

QScrollBar::handle:vertical:hover {
    background-color: #7E927D;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar:horizontal {
    background-color: #F4F0E8;
    height: 10px;
    margin: 2px;
}

QScrollBar::handle:horizontal {
    background-color: #C9C2B5;
    border-radius: 5px;
    min-width: 25px;
}

QScrollBar::handle:horizontal:hover {
    background-color: #7E927D;
}

QScrollBar::add-line:horizontal,
QScrollBar::sub-line:horizontal {
    width: 0px;
}
"""
