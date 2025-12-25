from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QMessageBox,
    QTreeWidget,
    QTreeWidgetItem,
    QInputDialog,
)
from models.entry import PasswordEntry
from models.folder import Folder
from services.validator import EntryValidator, ValidationError
from services.auth import AuthService
from ui.dialogs import PasswordConfirmDialog
from storage.json_storage import JsonStorage
from ui.entry_dialog import EntryDialog


class PasswordTab(QWidget):
    """
    Основная вкладка менеджера паролей:
    - дерево папок и вкладок
    - создание и изменение записей
    """

    def __init__(self):
        from storage.json_storage import JsonStorage
        super().__init__()
        self.folders: list[Folder] = []
        self._init_ui()
        self.folders = JsonStorage.load()
        self._load_tree()
        self.tree.itemDoubleClicked.connect(self._open_entry)

    def _load_tree(self) -> None:
        self.tree.clear()

        for folder in self.folders:
            folder_item = QTreeWidgetItem([folder.name])
            folder_item.setData(0, 1, folder)

            for entry in folder.entries:
                entry_item = QTreeWidgetItem([entry.login])
                entry_item.setData(0, 1, entry)
                folder_item.addChild(entry_item)

            self.tree.addTopLevelItem(folder_item)

    def _init_ui(self) -> None:
        main_layout = QHBoxLayout()

        self.tree = QTreeWidget()
        self.tree.setHeaderLabel("Папки и вкладки")

        main_layout.addWidget(self.tree, 2)
        main_layout.addLayout(self._form_layout(), 3)

        self.setLayout(main_layout)

    def _form_layout(self) -> QVBoxLayout:
        layout = QVBoxLayout()

        add_folder_btn = QPushButton("Создать папку")
        add_entry_btn = QPushButton("Создать вкладку")
        delete_btn = QPushButton("Удалить")

        add_folder_btn.clicked.connect(self._create_folder)
        add_entry_btn.clicked.connect(self._create_entry)
        delete_btn.clicked.connect(self._delete_selected)

        layout.addWidget(add_folder_btn)
        layout.addWidget(add_entry_btn)
        layout.addWidget(delete_btn)
        layout.addStretch()

        return layout

    # ---------- Папки ----------

    def _create_folder(self) -> None:
        name, ok = QInputDialog.getText(self, "Папка", "Название папки:")
        if not ok or not name.strip():
            return

        folder = Folder(name)
        self.folders.append(folder)

        item = QTreeWidgetItem([name])
        item.setData(0, 1, folder)
        self.tree.addTopLevelItem(item)
        JsonStorage.save(self.folders)

    def _delete_selected(self) -> None:
        item = self.tree.currentItem()
        if not item:
            return

        # если включён локальный пароль — подтверждаем
        if AuthService.is_enabled():
            dialog = PasswordConfirmDialog()
            if dialog.exec_() != dialog.Accepted:
                return

        confirm = QMessageBox.question(
            self,
            "Удаление",
            "Вы уверены, что хотите удалить выбранный элемент?",
        )

        if confirm != QMessageBox.Yes:
            return

        # УДАЛЕНИЕ ПАПКИ
        if item.parent() is None:
            folder: Folder = item.data(0, 1)
            self.folders.remove(folder)

            index = self.tree.indexOfTopLevelItem(item)
            self.tree.takeTopLevelItem(index)

        # УДАЛЕНИЕ ВКЛАДКИ
        else:
            parent_item = item.parent()
            folder: Folder = parent_item.data(0, 1)
            entry: PasswordEntry = item.data(0, 1)

            folder.remove_entry(entry)
            parent_item.removeChild(item)

        from storage.json_storage import JsonStorage
        JsonStorage.save(self.folders)

    # ---------- Вкладки ----------

    def _open_entry(self, item, column) -> None:
        if item.parent() is None:
            return

        entry = item.data(0, 1)
        dialog = EntryDialog(entry)

        if dialog.exec_():
            item.setText(0, entry.login)
            from storage.json_storage import JsonStorage
            JsonStorage.save(self.folders)

    def _create_entry(self) -> None:
        parent_item = self.tree.currentItem()
        if not parent_item or parent_item.parent():
            QMessageBox.warning(self, "Ошибка", "Выберите папку")
            return

        entry = PasswordEntry(login="", password="")
        dialog = EntryDialog(entry)

        if dialog.exec_():
            folder: Folder = parent_item.data(0, 1)
            folder.add_entry(entry)

            entry_item = QTreeWidgetItem([entry.login])
            entry_item.setData(0, 1, entry)
            parent_item.addChild(entry_item)

            JsonStorage.save(self.folders)



