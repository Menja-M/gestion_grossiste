from PySide6.QtWidgets import (QWidget, QPushButton, QVBoxLayout)

class SideBar(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout()

        home_button = QPushButton("Accueil")
        customer_button = QPushButton("Client")
        supplier_button = QPushButton("Fournisseur")
        purchase_button = QPushButton("Achat")
        sale_button = QPushButton("Vente")
        packing_button = QPushButton("Emballage")

        menus = [
            home_button,
            customer_button,
            supplier_button,
            purchase_button,
            sale_button,
            packing_button
        ]

        for menu in menus:
            menu.setStyleSheet("""
                QPushButton{
                    background:#8080FF;
                    padding:10px;
                    color:white;
                    border-radius:10px;
                    font-weight:bold;
                    margin-bottom:8px;
                    text-transform:uppercase;
                } 
                QPushButton:hover{
                    background:rgba(0,0,200,0.6);
                }    
            """)
            main_layout.addWidget(menu)

        main_layout.addStretch()

        self.setLayout(main_layout)
