import sys

from PySide6.QtWidgets import (QMainWindow, QWidget, QApplication, QVBoxLayout, QMessageBox, QSplitter, QHBoxLayout,
                               QLabel,
                               QPushButton, QSizePolicy, QLineEdit)
from PySide6.QtCore import Qt

from gui.views.product_views import ProductViews
from  sidebar import SideBar

class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestion Grossiste")
        self.setMinimumWidth(500)
        self.setMinimumHeight(500)
        self.showMaximized()
        self.init_ui()
        self.setStyleSheet("""
                QLineEdit, QComboBox{
                    padding:7px;   
                    border-radius:5px; 
                    border-bottom:2px solid skyblue;
                }
                QPushButton{
                    padding:8px 10px;
                    border-radius:5px;
                    background:rgba(0,0,0,0.1);
                }
                QPushButton:hover{
                    background:rgba(60,0,200,0.6);
                    color:white;
                }
        """)

    def init_ui(self):
        main_widget = QWidget()
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        header = self.create_header()
        splitter = QSplitter(Qt.Horizontal)

        self.product_form = ProductViews()
        splitter.addWidget(SideBar())
        splitter.addWidget(self.product_form)
        splitter.setSizes([200, 800])

        main_layout.addWidget(header)
        main_layout.addWidget(splitter)

        main_widget.setLayout(main_layout)

        self.setCentralWidget(main_widget)

    def create_header(self):
        header = QWidget()
        header.setFixedHeight(70)
        header.setStyleSheet("""
        QWidget{
            background:#8080FF;
        }
        
        """)

        layout = QHBoxLayout()

        title = QLabel("TOJO GROSSISTE")
        title.setStyleSheet("""
            QLabel{
                font-size:20px;
                font-weight:bold;
                padding:10px;
                color:white;
                background:none;
                
            }
        """)
        search_layout = QHBoxLayout()
        self.search_entry = QLineEdit()
        self.search_entry.setPlaceholderText("Rechercher le nom du produit...")
        self.search_entry.setStyleSheet("""
            border:none;
        """)
        self.search_entry.setMinimumWidth(400)
        search_layout.addWidget(self.search_entry, alignment=Qt.AlignCenter)

        spacer = QWidget()
        spacer.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        spacer.setStyleSheet("""
            QWidget{background:none;}
        """)
        spacer.setLayout(search_layout)

        disconnected_button = QPushButton("Se déconnecter")
        disconnected_button.setStyleSheet("""
            QPushButton{
            background:rgba(255,255,255,0.3);
            }
        """)

        layout.addWidget(title)
        layout.addWidget(spacer)
        layout.addWidget(disconnected_button)

        header.setLayout(layout)
        return header


if __name__ == "__main__":
    app = QApplication([])
    # app.setStyle("Fusion")
    window = App()
    window.show()
    sys.exit(app.exec())