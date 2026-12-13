
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QGroupBox,
    QTableWidget,
    QPushButton,
    QTextEdit,
    QHeaderView,
    QTableWidgetItem,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # Counters
        self.process_counter = 3
        self.resource_counter = 3

        # Window settings
        self.setWindowTitle("Resource Allocation Simulator")
        self.resize(1100, 750)

        # Main widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(25, 20, 25, 20)

        # Header
        title = QLabel("Resource Allocation Simulator")
        title.setObjectName("title")

        subtitle = QLabel(
            "Simulate resource allocation using Banker's Algorithm"
        )
        subtitle.setObjectName("subtitle")

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        # Top section
        top_layout = QHBoxLayout()
        top_layout.setSpacing(15)


        # ================= RESOURCES =================

        resources_group = QGroupBox("Resources")
        resources_layout = QVBoxLayout()

        resource_buttons_layout = QHBoxLayout()

        self.add_resource_button = QPushButton("+ Add Resource")
        self.remove_resource_button = QPushButton("- Remove Resource")

        resource_buttons_layout.addWidget(self.add_resource_button)
        resource_buttons_layout.addWidget(self.remove_resource_button)

        resources_layout.addLayout(resource_buttons_layout)

        self.resource_table = QTableWidget(3, 2)
        self.resource_table.setAlternatingRowColors(True)
        self.resource_table.setEditTriggers(
            QTableWidget.EditTrigger.DoubleClicked
        )

        self.resource_table.setHorizontalHeaderLabels([
            "Resource",
            "Total Instances"
        ])

        initial_resources = [
            ("Resource A", "10"),
            ("Resource B", "5"),
            ("Resource C", "7")
        ]

        for row, (name, total) in enumerate(initial_resources):
            self.resource_table.setItem(
                row, 0, QTableWidgetItem(name)
            )
            self.resource_table.setItem(
                row, 1, QTableWidgetItem(total)
            )

        self.resource_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.resource_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        resources_layout.addWidget(self.resource_table)
        resources_group.setLayout(resources_layout)

        # ================= PROCESSES =================


        # ================= PROCESSES =================

        processes_group = QGroupBox("Processes")
        processes_layout = QVBoxLayout()

        process_buttons_layout = QHBoxLayout()

        self.add_process_button = QPushButton("+ Add Process")
        self.remove_process_button = QPushButton("- Remove Process")

        process_buttons_layout.addWidget(self.add_process_button)
        process_buttons_layout.addWidget(self.remove_process_button)

        processes_layout.addLayout(process_buttons_layout)

    
        self.process_table = QTableWidget(3, 4)
        self.process_table.setAlternatingRowColors(True)
        self.process_table.setEditTriggers(
            QTableWidget.EditTrigger.DoubleClicked
        )



        self.process_table.setHorizontalHeaderLabels([
            "Process",
            "Allocation",
            "Max",
            "Need"
        ])

        for row in range(3):
            self.process_table.setItem(
                row, 0, QTableWidgetItem(f"P{row}")
            )

        self.process_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.process_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.process_table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )

        processes_layout.addWidget(self.process_table)
        processes_group.setLayout(processes_layout)

        # Add sections
        top_layout.addWidget(resources_group, 1)
        top_layout.addWidget(processes_group, 2)

        main_layout.addLayout(top_layout, 3)

        # Connect buttons
        self.add_resource_button.clicked.connect(self.add_resource)
        self.remove_resource_button.clicked.connect(self.remove_resource)

        self.add_process_button.clicked.connect(self.add_process)
        self.remove_process_button.clicked.connect(self.remove_process)

        # ================= RUN SIMULATION =================

        self.run_button = QPushButton("Run Simulation")
        self.run_button.setObjectName("runButton")

        main_layout.addWidget(self.run_button)

        # ================= RESULTS =================

        results_group = QGroupBox("Simulation Results")
        results_layout = QVBoxLayout()

        self.status_label = QLabel("Status: Waiting for simulation...")
        self.sequence_label = QLabel("Safe Sequence: Not calculated yet")

        results_layout.addWidget(self.status_label)
        results_layout.addWidget(self.sequence_label)

        results_group.setLayout(results_layout)

        # ================= EVENT LOG =================

        log_group = QGroupBox("Event Log")
        log_layout = QVBoxLayout()

        self.event_log = QTextEdit()
        self.event_log.setReadOnly(True)
        self.event_log.setPlaceholderText(
            "Simulation events will appear here..."
        )

        log_layout.addWidget(self.event_log)
        log_group.setLayout(log_layout)

        # Bottom section
        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(15)

        bottom_layout.addWidget(results_group, 1)
        bottom_layout.addWidget(log_group, 2)

        main_layout.addLayout(bottom_layout, 2)

        central_widget.setLayout(main_layout)

    # ================= PROCESS FUNCTIONS =================

    def add_process(self):
        row_count = self.process_table.rowCount()

        self.process_table.insertRow(row_count)

        self.process_table.setItem(
            row_count,
            0,
            QTableWidgetItem(f"P{self.process_counter}")
        )

        self.process_counter += 1

    def remove_process(self):
        selected_row = self.process_table.currentRow()

        if selected_row < 0:
            return

        self.process_table.removeRow(selected_row)

    # ================= RESOURCE FUNCTIONS =================

    def add_resource(self):
        row_count = self.resource_table.rowCount()

        self.resource_table.insertRow(row_count)

        self.resource_table.setItem(
            row_count,
            0,
            QTableWidgetItem(f"Resource {self.resource_counter}")
        )

        self.resource_table.setItem(
            row_count,
            1,
            QTableWidgetItem("0")
        )

        self.resource_counter += 1

    def remove_resource(self):
        selected_row = self.resource_table.currentRow()

        if selected_row < 0:
            return

        self.resource_table.removeRow(selected_row)
