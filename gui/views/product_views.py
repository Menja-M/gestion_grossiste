from PySide6.QtWidgets import (QWidget, QApplication, QLineEdit, QComboBox, QLabel, QPushButton, QFormLayout,
                               QHBoxLayout, QVBoxLayout, QGroupBox, QSpinBox, QMessageBox, QTableWidget, QHeaderView,
                               QAbstractItemView, QTableWidgetItem)
import sys
from django.utils import timezone

import config
from app.models import Product, Category, Packing
from service.category_service import CategoryService
from service.packing_service import PackingService
from service.product_service import ProductService


class ProductViews(QWidget):
    def __init__(self, instance:Product=None):
        super().__init__()
        self.instance = instance
        self.category_service = CategoryService()
        self.packing_service = PackingService()
        self.product_service = ProductService()

        self.render_layout = QVBoxLayout()
        self.init_ui()
        self.fill_fields()
        self.behavior_button()

        self.page_counter = 1


    @property
    def product_name(self):
        return self.name_entry.text()

    @property
    def category(self):
        return self.category_entry.currentText()

    @property
    def packing(self):
        return self.packing_entry.currentText()

    @property
    def stock(self):
        return self.stock_entry.text()

    @property
    def unitary_cost(self):
        return self.unitary_cost_entry.text()

    @property
    def sale_cost(self):
        return self.sale_cost_entry.text()

    def init_ui(self):
        self.init_form()
        self.init_table()
        self.setLayout(self.render_layout)

    def init_form(self):
        main_layout = QHBoxLayout()

        # formulaire
        form_group_box = QGroupBox("Produit")
        form_main_layout = QHBoxLayout()
        form_layout = QFormLayout()
        form_widget = QWidget()

        self.name_entry = QLineEdit()
        self.category_entry = QComboBox()
        self.load_category()

        self.packing_entry = QComboBox()
        self.load_packing()

        self.unitary_cost_entry = QLineEdit()
        self.stock_entry = QLineEdit()
        self.sale_cost_entry = QLineEdit()

        form_layout.addRow("Nom du produit :", self.name_entry)
        form_layout.addRow("Catégorie :", self.category_entry)
        form_layout.addRow("Emballage :", self.packing_entry)
        form_layout.addRow("Quantité :", self.stock_entry)
        form_layout.addRow("Prix Unitaire :", self.unitary_cost_entry)
        form_layout.addRow("Prix de vente :", self.sale_cost_entry)

        form_widget.setLayout(form_layout)

        button_layout = QVBoxLayout()
        button_widget = QWidget()

        self.add_button = QPushButton("Ajouter")
        self.add_button.clicked.connect(self.add_product)

        self.update_button = QPushButton("Modifier")
        self.delete_button = QPushButton("Supprimer")

        reset_button = QPushButton("Effacer le formulaire")
        reset_button.clicked.connect(self.reset)
        buttons = [
            self.add_button,
            self.update_button,
            self.delete_button,
            reset_button
        ]
        for button in buttons:
            button_layout.addWidget(button)
        button_layout.addStretch()

        button_widget.setLayout(button_layout)

        form_main_layout.addWidget(form_widget)
        form_main_layout.addWidget(button_widget)
        # form_main_layout.addStretch()

        form_group_box.setMaximumWidth(600)

        form_group_box.setLayout(form_main_layout)

        # historique
        history_group_box = QGroupBox("Historique")

        # history_group_box.setMaximumWidth(400)

        main_layout.addWidget(form_group_box)
        main_layout.addWidget(history_group_box)

        self.render_layout.addLayout(main_layout)


    def init_table(self):
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID",
            "Nom",
            "Catégorie",
            "Quantité",
            "Prix Achat",
            "Prix Vente",
            "Emballage",
            "Date Ajout"
        ])
        self.table.setColumnHidden(0, True)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSortingEnabled(True)
        self.fill_table()

        layout_pagination = QHBoxLayout()

        indication_page_label = QLabel("1/20 produits")

        self.previous_button = QPushButton("Précédent")
        self.next_button = QPushButton("Suivant")
        self.next_button.clicked.connect(self.increment_page)

        layout_pagination.addWidget(indication_page_label)
        layout_pagination.addStretch()
        layout_pagination.addWidget(self.previous_button)
        layout_pagination.addWidget(self.next_button)

        self.render_layout.addWidget(self.table)
        self.render_layout.addLayout(layout_pagination)

    def fill_table(self):
        self.product_page = self.product_service.getObjectPage(1)
        products = self.product_page.object_list
        self.table.setRowCount(len(products))
        for i, product in enumerate(products):
            added_date = product.added_date.strftime("%d/%m/%Y %H:%M") if product.added_date else "N/A"
            self.table.setItem(i, 0, QTableWidgetItem(str(product.id)))
            self.table.setItem(i, 1, QTableWidgetItem(product.name))
            self.table.setItem(i, 2, QTableWidgetItem(product.category.name))
            self.table.setItem(i, 3, QTableWidgetItem(str(product.stock)))
            self.table.setItem(i, 4, QTableWidgetItem(str(product.unitary_cost)))
            self.table.setItem(i, 5, QTableWidgetItem(str(product.sale_cost)))
            self.table.setItem(i, 6, QTableWidgetItem(product.packing.type))
            self.table.setItem(i, 7, QTableWidgetItem(added_date))

    def increment_page(self):
        self.product_page = self.product_service.getObjectPage(self.page_counter)
        products = self.product_page.object_list
        if self.product_page.has_next():
            self.page_counter += 1
        return products
    def decrement_page(self):
        self.product_page = self.product_service.getObjectPage(self.page_counter)
        products = self.product_page.object_list
        if self.product_page.has_previous():
            self.page_counter -= 1
        return products

    def load_category(self):
        all_categories = self.category_service.strFindAll()
        self.category_entry.addItems(all_categories)

    def load_packing(self):
        all_packings = self.packing_service.strFindAll()
        self.packing_entry.addItems(all_packings)

    def fill_fields(self):
        if self.instance:
            self.name_entry.setText(str(self.instance.name))
            self.unitary_cost_entry.setText(str(self.instance.unitary_cost))
            self.stock_entry.setText(str(self.instance.stock))
            self.sale_cost_entry.setText(str(self.instance.sale_cost))
            self.__checked_category()
            self.__cheched_packing()

    def __checked_category(self):
        if not self.instance: return
        category = self.instance.category
        if category in self.category_service.findAll():
            self.category_entry.setCurrentText(str(category))

    def __cheched_packing(self):
        if not self.instance: return
        packing = self.instance.packing
        if packing in self.packing_service.findAll():
            self.packing_entry.setCurrentText(str(packing))

    def is_valid(self):
        dialog_title = "Erreur de validation"
        if not self.product_name:
            QMessageBox.critical(self, dialog_title, "Le nom du produit ne peut pas être vide.")
            return False
        if not self.stock:
            QMessageBox.critical(self, dialog_title, "Le quantité du produit ne peux pas être vide.")
            return False
        if not self.unitary_cost:
            QMessageBox.critical(self, dialog_title, "Le prix unitaire ne peux pas être vide.")
            return False
        if not self.sale_cost:
            QMessageBox.critical(self, dialog_title, "Le prix de vente ne peux pas être vide.")
            return False
        return True

    def reset(self):
        self.name_entry.setText("")
        self.category_entry.setCurrentIndex(0)
        self.packing_entry.setCurrentIndex(0)
        self.unitary_cost_entry.setText("")
        self.sale_cost_entry.setText("")
        self.stock_entry.setText("")

    def add_product(self):
        if self.is_valid():
            p = Product(
                name=self.name_entry.text(),
                unitary_cost=int(self.unitary_cost_entry.text()),
                stock=int(self.stock_entry.text()),
                sale_cost=int(self.sale_cost_entry.text()),
                packing=self.getSelectedPacking(),
                category=self.getSelectedCategory(),
                amount=self.getAmount(),
                added_date=timezone.now()
            )
            p.save()
            self.reset()
            self.fill_table()

    def getSelectedCategory(self):
        try:
            category = Category.objects.get(name=self.category.strip())
            return category
        except Category.DoesNotExist as e:
            raise e

    def getSelectedPacking(self):
        try:
            packing = Packing.objects.get(type=self.packing.strip())
            return packing
        except Packing.DoesNotExist as e:
            raise e

    def getAmount(self):
        try:
            return int(self.unitary_cost) * int(self.stock)
        except Exception as e:
            raise e

    def behavior_button(self):
        if self.instance:
            self.add_button.setDisabled(True)
            self.update_button.setDisabled(False)
            self.delete_button.setDisabled(False)
        else:
            self.add_button.setDisabled(False)
            self.update_button.setDisabled(True)
            self.delete_button.setDisabled(True)




if __name__ == "__main__":
    app = QApplication([])
    app.setStyle("Fusion")
    p = Product.objects.get(id=1)
    product_form = ProductViews()

    product_form.show()
    sys.exit(app.exec())



