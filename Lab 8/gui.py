import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QLabel, QVBoxLayout,
                               QHBoxLayout, QWidget, QListWidget, QPushButton,
                               QDateEdit, QLineEdit, QFileDialog, QSizePolicy)
from PySide6.QtGui import QColor, QPalette, QFont
from PySide6.QtCore import QDate, Qt

from helpers.entries_type import LogTuple, log_to_LogTuple

_VALUES = ["Remote host", "Date", "Time", "Timezone", "Status code", "Method", "Resource", "Size"]


class LogViewerApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.logs = []
        self.filtered_logs = []
        self.current_index = -1
        self.value_labels = {}

        self.setWindowTitle("Log Browser")
        self.setFixedSize(1000, 520)

        main_widget = QWidget()
        main_layout = QVBoxLayout(main_widget)

        # File path layout
        file_path_layout = QHBoxLayout()
        self.file_path = QLineEdit()
        self.file_path.setReadOnly(True)
        open_button = QPushButton("Open")
        open_button.setFixedWidth(60)
        open_button.clicked.connect(self.open_file)
        file_path_layout.addWidget(self.file_path)
        file_path_layout.addWidget(open_button)
        main_layout.addLayout(file_path_layout)

        # Middle layout (filter, list, labels)
        middle_layout = QHBoxLayout()
        list_and_filter_layout = QVBoxLayout()

        # Filter layout
        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(5)

        from_label = QLabel("From:")
        self.from_date = QDateEdit(calendarPopup=True)
        self.from_date.setFixedWidth(120)
        self.from_date.setDate(QDate.currentDate())

        to_label = QLabel("To:")
        self.to_date = QDateEdit(calendarPopup=True)
        self.to_date.setFixedWidth(120)
        self.to_date.setDate(QDate.currentDate())

        self.filter_button = QPushButton("Filter")
        self.filter_button.clicked.connect(self.filter_logs)
        self.filter_button.setEnabled(False)

        # Adding Clear button
        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_filter)
        self.clear_button.setEnabled(False)  # Initially disabled

        # Add elements to the layout
        filter_layout.addWidget(from_label)
        filter_layout.addWidget(self.from_date)
        filter_layout.addWidget(to_label)
        filter_layout.addWidget(self.to_date)
        filter_layout.addStretch()
        filter_layout.addWidget(self.filter_button)
        filter_layout.addWidget(self.clear_button)

        list_and_filter_layout.addLayout(filter_layout)

        # List of logs
        self.log_list = QListWidget()
        self.log_list.currentRowChanged.connect(self.display_log_details)
        self.log_list.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        list_and_filter_layout.addWidget(self.log_list)

        # Detail labels
        detail_layout = QVBoxLayout()

        label_width = 140
        value_width = 300

        for value in _VALUES:
            label = self.create_styled_label(value_width)
            detail_layout.addWidget(self.create_detail_pair(value + ":", label, label_width))
            self.value_labels[value] = label

        detail_widget = QWidget()
        detail_widget.setLayout(detail_layout)
        detail_widget.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Expanding)

        middle_layout.addLayout(list_and_filter_layout)
        middle_layout.addWidget(detail_widget)
        main_layout.addLayout(middle_layout)

        # Navigation layout
        navigation_layout = QHBoxLayout()
        self.prev_button = QPushButton("Previous")
        self.prev_button.clicked.connect(self.previous_log)
        navigation_layout.addWidget(self.prev_button)
        navigation_layout.addStretch()
        self.next_button = QPushButton("Next")
        self.next_button.setFixedWidth(70)
        self.next_button.clicked.connect(self.next_log)
        navigation_layout.addWidget(self.next_button)
        main_layout.addLayout(navigation_layout)

        self.setCentralWidget(main_widget)
        self.update_navigation_buttons()

    def create_detail_pair(self, label_text: str, value_label: QLabel, label_width: int):
        """
        Create a pair of labels for displaying log details.
        """
        layout = QHBoxLayout()

        label = QLabel(label_text)
        label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        label.setFixedWidth(label_width)
        label.setFont(QFont("Arial", 10))
        palette = QPalette()
        palette.setColor(QPalette.WindowText, QColor("white"))
        label.setPalette(palette)

        layout.addWidget(label)
        layout.addStretch(1)
        layout.addWidget(value_label)
        layout.addStretch(1)
        container = QWidget()
        container.setLayout(layout)

        return container

    def create_styled_label(self, fixed_width: int, text: str = ""):
        """
        Create a styled label with a fixed width.
        """
        label = QLabel(text)
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("white"))
        palette.setColor(QPalette.WindowText, QColor("black"))
        label.setAutoFillBackground(True)
        label.setPalette(palette)
        label.setMargin(5)
        label.setFixedWidth(fixed_width)
        return label

    def open_file(self):
        """
        Open a log file and load logs from it.
        """
        file_path, _ = QFileDialog.getOpenFileName(self, "Open Log File", "", "Log Files (*.log);;All Files (*)")
        if file_path:
            self.file_path.setText(file_path)
            with open(file_path, "r", encoding="utf-8") as file:
                self.logs = [log_to_LogTuple(line.strip()) for line in file]
            self.load_logs_to_display()

    def load_logs_to_display(self):
        """
        Load logs to be displayed in the list and detail view.
        """

        self.filtered_logs = self.logs
        self.update_log_list()
        self.current_index = 0
        self.display_log_details(self.current_index)

    def display_log_details(self, index: int):
        """
        Display the details of the selected log.
        """
        if index >= 0 and index < len(self.logs):
            log = self.logs[index]
            self.value_labels["Remote host"].setText(log.hostname if log.hostname else "N/A")
            self.value_labels["Date"].setText(log.datetime.strftime("%Y-%m-%d") if log.datetime else "N/A")
            self.value_labels["Time"].setText(log.datetime.strftime("%H:%M:%S") if log.datetime else "N/A")
            self.value_labels["Timezone"].setText(log.datetime.strftime("%z") if log.datetime else "N/A")
            self.value_labels["Status code"].setText(str(log.status_code))
            self.value_labels["Method"].setText(log.method if log.method else "N/A")
            self.value_labels["Resource"].setText(log.http_path if log.http_path else "N/A")
            self.value_labels["Size"].setText(str(log.byte_size))
            self.current_index = index

        self.update_navigation_buttons()

    def update_log_list(self):
        """
        Update the list of logs displayed in the UI.
        """
        self.log_list.clear()
        for log in self.filtered_logs:
            text = f'{log.original_line[:60]}...'
            self.log_list.addItem(text)
        self.update_filter_button()

    def filter_logs(self):
        """
        Filter the logs based on the date range.
        """
        self.clear_button.setEnabled(True)
        fromDate = self.from_date.date()
        toDate = self.to_date.date()
        self.filtered_logs = [log for log in self.logs if
                              fromDate <= log.datetime.date() <= toDate]
        self.update_log_list()

    def clear_filter(self):
        """
        Clear the filter and display all logs.
        """

        self.clear_button.setEnabled(False)  # Disable the clear button after clearing the filter

        self.from_date.setDate(QDate.currentDate())
        self.to_date.setDate(QDate.currentDate())
        self.filtered_logs = self.logs
        self.update_log_list()

    def next_log(self):
        """
        Next log button handler.
        """
        if self.current_index < len(self.logs) - 1:
            self.current_index += 1
            self.log_list.setCurrentRow(self.current_index)
            self.display_log_details(self.current_index)

    def previous_log(self):
        """
        Previous log button handler.
        """
        if self.current_index > 0:
            self.current_index -= 1
            self.log_list.setCurrentRow(self.current_index)
            self.display_log_details(self.current_index)

    def update_navigation_buttons(self):
        """
        Update the state of the navigation buttons.
        """
        self.prev_button.setEnabled(self.current_index > 0)
        self.next_button.setEnabled(self.current_index < len(self.logs) - 1)

    def update_filter_button(self):
        """
        Update the state of the filter button.
        """
        self.filter_button.setEnabled(len(self.filtered_logs) > 0)


def main():
    app = QApplication(sys.argv)
    viewer = LogViewerApp()
    viewer.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
