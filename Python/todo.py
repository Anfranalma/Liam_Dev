import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QListWidget, QListWidgetItem, QDialog, QLabel

class TaskItem(QWidget):
    def __init__(self, task_name, parent=None):
        super(TaskItem, self).__init__(parent)

        self.task_name = task_name

        layout = QVBoxLayout()

        label = QLabel(task_name)
        edit_button = QPushButton("Edit")
        delete_button = QPushButton("Delete")

        edit_button.clicked.connect(self.edit_task)
        delete_button.clicked.connect(self.delete_task)

        layout.addWidget(label)
        layout.addWidget(edit_button)
        layout.addWidget(delete_button)

        self.setLayout(layout)

    def edit_task(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Edit Task")

        layout = QVBoxLayout()

        label = QLabel("Edit Task:")
        edit_field = QLineEdit()
        edit_field.setText(self.task_name)
        save_button = QPushButton("Save Changes")

        layout.addWidget(label)
        layout.addWidget(edit_field)
        layout.addWidget(save_button)

        save_button.clicked.connect(self.save_task)

        dialog.setLayout(layout)
        dialog.exec_()

    def save_task(self):
        new_task_name = self.sender().parent().findChild(QLineEdit).text()
        if new_task_name != self.task_name:
            self.task_name = new_task_name

    def delete_task(self):
        self.parent().delete_task(self)

class ToDoApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("To-Do List App")
        self.setGeometry(100, 100, 400, 300)

        self.tasks = []

        self.layout = QVBoxLayout()

        self.input_field = QLineEdit()
        self.add_button = QPushButton("Add Task")
        self.task_list = QListWidget()

        self.layout.addWidget(self.input_field)
        self.layout.addWidget(self.add_button)
        self.layout.addWidget(self.task_list)

        self.add_button.clicked.connect(self.add_task)

        self.setLayout(self.layout)

    def add_task(self):
        task_name = self.input_field.text()
        if task_name:
            task_item = TaskItem(task_name, parent=self)
            self.tasks.append(task_item)
            list_item = QListWidgetItem(self.task_list)
            list_item.setSizeHint(task_item.sizeHint())
            self.task_list.setItemWidget(list_item, task_item)
            self.input_field.clear()

    def delete_task(self, task_item):
        self.tasks.remove(task_item)
        index = self.task_list.indexAt(task_item.pos())
        self.task_list.takeItem(index.row())

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ToDoApp()
    window.show()
    sys.exit(app.exec_())
