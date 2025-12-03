import sys
from PyQt6.QtCore import QUrl
from PyQt6.QtWidgets import QApplication, QMainWindow, QLineEdit, QToolBar, QWidget, QVBoxLayout
from PyQt6.QtWebEngineWidgets import QWebEngineView

class SimpleBrowser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple Python Web Browser")
        self.setGeometry(100, 100, 1000, 600) # x, y, width, height

        # Create a central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        # Web view widget
        self.browser = QWebEngineView()
        layout.addWidget(self.browser)

        # Toolbar
        nav_toolbar = QToolBar("Navigation")
        self.addToolBar(nav_toolbar)

        # Back button
        back_btn = nav_toolbar.addAction("Back")
        back_btn.triggered.connect(self.browser.back)

        # Forward button
        forward_btn = nav_toolbar.addAction("Forward")
        forward_btn.triggered.connect(self.browser.forward)

        # Reload button
        reload_btn = nav_toolbar.addAction("Reload")
        reload_btn.triggered.connect(self.browser.reload)

        # Home button (opens Google by default)
        home_btn = nav_toolbar.addAction("Home")
        home_btn.triggered.connect(self.navigate_home)

        # URL bar
        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        nav_toolbar.addWidget(self.url_bar)

        # Update URL bar when the browser navigates
        self.browser.urlChanged.connect(self.update_url_bar)

        # Set initial homepage
        self.navigate_home()

    def navigate_home(self):
        # Default starting page
        self.browser.setUrl(QUrl("https://www.google.com"))

    def navigate_to_url(self):
        # Get the URL from the bar and ensure it has a scheme (http/https)
        q = QUrl(self.url_bar.text())
        if q.scheme() == "":
            q.setScheme("http")
        self.browser.setUrl(q)

    def update_url_bar(self, q):
        # Update the text in the URL bar to match the current page URL
        self.url_bar.setText(q.toString())
        self.url_bar.setCursorPosition(0)

# Main application entry point
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SimpleBrowser()
    window.show()
    sys.exit(app.exec())
