from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
import os
import re

class TimeTamerStyles:
    # Font configurations
    FONTS = {
        'header': QFont('Segoe UI', 10, QFont.Weight.Bold),
        'normal': QFont('Segoe UI', 9),
        'small': QFont('Segoe UI', 8),
        'button': QFont('Segoe UI', 9, QFont.Weight.Medium)
    }

    @staticmethod
    def apply_styles(main_window):
        style_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'styles.qss')
        with open(style_path, 'r') as f:
            style = f.read()
        main_window.setStyleSheet(style)
        pass
        
        # Extract color definitions
        color_vars = {}
        for line in style.split('\n'):
            if '$' in line and ':' in line and '#' in line:
                var_name, color = line.split(':', 1)
                var_name = var_name.strip()
                color = color.split(';')[0].strip()
                if var_name.startswith('$'):
                    color_vars[var_name] = color

        # Replace color variables in the style
        for var_name, color in color_vars.items():
            style = style.replace(var_name, color)

        # Remove color definitions section
        style = re.sub(r'/\* Color Definitions \*/.*?/\* Base styles \*/', '/* Base styles */', style, flags=re.DOTALL)
        
        main_window.setStyleSheet(style)

    @staticmethod
    def setup_tree_widget(tree):
        tree.setAlternatingRowColors(True)
        tree.setAnimated(True)
        header = tree.header()
        header.setVisible(True)
        header.setStretchLastSection(True)
        
        tree.setColumnWidth(0, 300)
        tree.setColumnWidth(1, 100)
        tree.setColumnWidth(2, 100)
        tree.setColumnWidth(3, 150)
        tree.setColumnWidth(4, 150)

    @staticmethod
    def setup_status_labels(status_label, current_window_label):
        status_label.setFont(TimeTamerStyles.FONTS['header'])
        current_window_label.setFont(TimeTamerStyles.FONTS['normal'])
        status_label.setObjectName("status_label")

    @staticmethod
    def setup_button(start_button):
        start_button.setFont(TimeTamerStyles.FONTS['button'])
        start_button.setCursor(Qt.CursorShape.PointingHandCursor)

    @staticmethod
    def setup_timer_label(timer_label):
        timer_label.setFont(TimeTamerStyles.FONTS['header'])
        timer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        timer_label.setObjectName("timer_label")