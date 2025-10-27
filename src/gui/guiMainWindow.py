import sys
import win32gui
import win32process
import psutil
from datetime import datetime
from PyQt6.QtWidgets import (QMainWindow, QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QTreeWidget, QTreeWidgetItem, QFrame)
from PyQt6.QtCore import QTimer, Qt
from src.core.categoryManager import CategoryManager
from src.core.dataManager import DataManager
from src.gui.guiStyles import TimeTamerStyles

class MainWindow(QMainWindow):
    def __init__(self, window_times, category_manager, data_manager):
        super().__init__()
        self.window_times = window_times
        self.category_manager = category_manager
        self.data_manager = data_manager
        self.tracking_start_time = None
        self.elapsed_time = 0
        self.update_interval = 1000  # 1 second
        self.running = False
        self.current_window = None
        self.start_time = None
        
        self.setWindowTitle("TimeTamer")
        self.setGeometry(100, 100, 900, 700)
        self.setup_gui()
        
        # Apply styles
        TimeTamerStyles.apply_styles(self)

        # Initialize timer for window tracking
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_window_info)

    def setup_gui(self):
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Status section
        status_frame = QFrame()
        status_layout = QHBoxLayout(status_frame)
        self.status_label = QLabel("Not tracking")
        self.current_window_label = QLabel("Current window: None")
        status_layout.addWidget(self.status_label)
        status_layout.addWidget(self.current_window_label)
        layout.addWidget(status_frame)

        # Control button
        button_frame = QFrame()
        button_layout = QHBoxLayout(button_frame)
        self.tracking_button = QPushButton("Start Tracking")
        self.tracking_button.clicked.connect(self.toggle_tracking)
        button_layout.addWidget(self.tracking_button)
        layout.addWidget(button_frame)

        # Statistics TreeWidget
        self.tree = QTreeWidget()
        self.tree.setColumnCount(5)

        # Create and set header item explicitly
        header_item = QTreeWidgetItem()
        header_item.setText(0, "Window")
        header_item.setText(1, "Process")
        header_item.setText(2, "Duration")
        header_item.setText(3, "Category")
        header_item.setText(4, "Last Active")
        self.tree.setHeaderItem(header_item)

        # Debug: Print header texts
        print("Header texts:")
        for i in range(5):
            print(f"Column {i}: {self.tree.headerItem().text(i)}")

        # Ensure header is visible
        self.tree.header().setVisible(True)
        layout.addWidget(self.tree)

        # Timer label
        self.timer_label = QLabel("Tracking time: 00:00:00")
        layout.addWidget(self.timer_label)

        # Apply styles after all widgets are created
        TimeTamerStyles.setup_status_labels(self.status_label, self.current_window_label)
        TimeTamerStyles.setup_button(self.tracking_button)
        TimeTamerStyles.setup_tree_widget(self.tree)
        TimeTamerStyles.setup_timer_label(self.timer_label)

    def toggle_tracking(self):
        if not self.running:
            # Start tracking
            self.running = True
            self.tracking_start_time = datetime.now()
            self.tracking_button.setText("Stop Tracking")
            self.status_label.setText("Tracking active")
            self.timer.start(self.update_interval)
        else:
            # Stop tracking
            self.running = False
            self.tracking_start_time = None
            self.elapsed_time = 0
            self.timer.stop()
            self.tracking_button.setText("Start Tracking")
            self.status_label.setText("Tracking stopped")
            self.timer_label.setText("Tracking time: 00:00:00")
            self.data_manager.save_to_csv()

    def update_timer_label(self):
        if self.tracking_start_time:
            current_time = datetime.now()
            elapsed = current_time - self.tracking_start_time
            total_seconds = int(elapsed.total_seconds())
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            seconds = total_seconds % 60
            self.timer_label.setText(f"Tracking time: {hours:02d}:{minutes:02d}:{seconds:02d}")

    def update_window_info(self):
        try:
            self.update_timer_label()
            window = win32gui.GetForegroundWindow()
            window_title = win32gui.GetWindowText(window)
            process_id = win32process.GetWindowThreadProcessId(window)[1]
            process = psutil.Process(process_id)
            process_name = process.name()
            
            # Update the current window label
            if window_title:
                self.current_window_label.setText(f"Current Window: {window_title}")
            else:
                self.current_window_label.setText("Current Window: None")
                
            current_time = datetime.now()
            time_str = current_time.strftime("%Y-%m-%d %H:%M:%S")
            
            if window_title:
                if window_title not in self.window_times:
                    self.window_times[window_title] = {
                        "process": process_name,
                        "duration": 0,
                        "last_active": time_str
                    }
                else:
                    self.window_times[window_title]["duration"] += self.update_interval / 1000
                    self.window_times[window_title]["last_active"] = time_str
                
                self.update_tree()
                
        except Exception as e:
            print(f"Error updating window info: {e}")
            self.current_window_label.setText("Current Window: Error")

    def update_tree(self):
        self.tree.clear()
        for window, data in self.window_times.items():
            duration = data["duration"]
            hours = int(duration // 3600)
            minutes = int((duration % 3600) // 60)
            seconds = int(duration % 60)
            duration_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            
            category = self.category_manager.get_website_category(window, data["process"])
            
            item = QTreeWidgetItem([
                window[:50],
                data["process"],
                duration_str,
                category,
                data["last_active"]
            ])
            self.tree.addTopLevelItem(item)

class TimeTamerGUI:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.window_times = {}
        self.category_manager = CategoryManager()
        self.data_manager = DataManager(self.window_times, self.category_manager)
        self.main_window = MainWindow(self.window_times, self.category_manager, self.data_manager)
        self.main_window.show()

    # Start the main event loop
    def run(self):
        return self.app.exec()