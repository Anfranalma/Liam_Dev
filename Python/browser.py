import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout
from PyQt5.QtWebEngineWidgets import QWebEngineView

class Browser(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('My Browser')

        # Create a web view
        self.webview = QWebEngineView(self)

        # Load a web page
        self.webview.load('https://www.google.com')

        # Add the web view to the layout
        layout = QVBoxLayout()
        layout.addWidget(self.webview)
        self.setLayout(layout)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    browser = Browser()
    browser.show()
    sys.exit(app.exec_())
