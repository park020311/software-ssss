import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QLineEdit, QLabel, QFileDialog, QMessageBox, QStatusBar
)
from PyQt6.QtCore import Qt

# Import the core conversion logic
from core.base64_converter import file_to_base64, base64_to_file

class Base64ConverterApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('PyQt6 Base64 Converter')
        self.setGeometry(100, 100, 600, 250)

        # Main layout
        main_layout = QVBoxLayout()

        # --- Encoding Section ---
        encode_label = QLabel('File to Base64 Encoding')
        encode_label.setStyleSheet("font-weight: bold;")
        main_layout.addWidget(encode_label)

        # Input file selection for encoding
        input_file_layout = QHBoxLayout()
        self.encode_input_path = QLineEdit()
        self.encode_input_path.setPlaceholderText('Select file to encode...')
        input_file_layout.addWidget(self.encode_input_path)
        encode_input_btn = QPushButton('Browse')
        encode_input_btn.clicked.connect(self.browse_encode_input_file)
        input_file_layout.addWidget(encode_input_btn)
        main_layout.addLayout(input_file_layout)

        # Output file selection for encoding
        encode_output_layout = QHBoxLayout()
        self.encode_output_path = QLineEdit()
        self.encode_output_path.setPlaceholderText('Select output .txt file for Base64...')
        encode_output_layout.addWidget(self.encode_output_path)
        encode_output_btn = QPushButton('Browse')
        encode_output_btn.clicked.connect(self.browse_encode_output_file)
        encode_output_layout.addWidget(encode_output_btn)
        main_layout.addLayout(encode_output_layout)

        # Encode button
        encode_btn = QPushButton('Encode File to Base64')
        encode_btn.clicked.connect(self.perform_encoding)
        main_layout.addWidget(encode_btn)

        main_layout.addSpacing(20)

        # --- Decoding Section ---
        decode_label = QLabel('Base64 to File Decoding')
        decode_label.setStyleSheet("font-weight: bold;")
        main_layout.addWidget(decode_label)

        # Input file selection for decoding
        decode_input_layout = QHBoxLayout()
        self.decode_input_path = QLineEdit()
        self.decode_input_path.setPlaceholderText('Select .txt file containing Base64...')
        decode_input_layout.addWidget(self.decode_input_path)
        decode_input_btn = QPushButton('Browse')
        decode_input_btn.clicked.connect(self.browse_decode_input_file)
        decode_input_layout.addWidget(decode_input_btn)
        main_layout.addLayout(decode_input_layout)

        # Output file selection for decoding
        decode_output_layout = QHBoxLayout()
        self.decode_output_path = QLineEdit()
        self.decode_output_path.setPlaceholderText('Select output file for decoded content...')
        decode_output_layout.addWidget(self.decode_output_path)
        decode_output_btn = QPushButton('Browse')
        decode_output_btn.clicked.connect(self.browse_decode_output_file)
        decode_output_layout.addWidget(decode_output_btn)
        main_layout.addLayout(decode_output_layout)

        # Decode button
        decode_btn = QPushButton('Decode Base64 to File')
        decode_btn.clicked.connect(self.perform_decoding)
        main_layout.addWidget(decode_btn)

        # Status bar
        self.status_bar = QStatusBar()
        main_layout.addWidget(self.status_bar)
        self.status_bar.showMessage('Ready')

        self.setLayout(main_layout)

    def browse_encode_input_file(self):
        filepath, _ = QFileDialog.getOpenFileName(self, 'Select File to Encode')
        if filepath:
            self.encode_input_path.setText(filepath)

    def browse_encode_output_file(self):
        filepath, _ = QFileDialog.getSaveFileName(self, 'Save Base64 as Text File', filter='Text Files (*.txt)')
        if filepath:
            if not filepath.endswith('.txt'):
                filepath += '.txt'
            self.encode_output_path.setText(filepath)

    def browse_decode_input_file(self):
        filepath, _ = QFileDialog.getOpenFileName(self, 'Select Base64 Text File', filter='Text Files (*.txt)')
        if filepath:
            self.decode_input_path.setText(filepath)

    def browse_decode_output_file(self):
        filepath, _ = QFileDialog.getSaveFileName(self, 'Save Decoded File')
        if filepath:
            self.decode_output_path.setText(filepath)

    def perform_encoding(self):
        input_file = self.encode_input_path.text()
        output_file = self.encode_output_path.text()

        if not input_file or not output_file:
            QMessageBox.warning(self, 'Input Error', 'Please select both input and output files for encoding.')
            return

        try:
            self.status_bar.showMessage(f'Encoding {input_file}...')
            file_to_base64(input_file, output_file)
            self.status_bar.showMessage(f'Successfully encoded {input_file} to {output_file}', 5000)
            QMessageBox.information(self, 'Success', 'File encoded successfully!')
        except Exception as e:
            self.status_bar.showMessage(f'Error during encoding: {e}', 5000)
            QMessageBox.critical(self, 'Error', f'Failed to encode file: {e}')

    def perform_decoding(self):
        input_file = self.decode_input_path.text()
        output_file = self.decode_output_path.text()

        if not input_file or not output_file:
            QMessageBox.warning(self, 'Input Error', 'Please select both input and output files for decoding.')
            return

        try:
            self.status_bar.showMessage(f'Decoding {input_file}...')
            base64_to_file(input_file, output_file)
            self.status_bar.showMessage(f'Successfully decoded {input_file} to {output_file}', 5000)
            QMessageBox.information(self, 'Success', 'File decoded successfully!')
        except Exception as e:
            self.status_bar.showMessage(f'Error during decoding: {e}', 5000)
            QMessageBox.critical(self, 'Error', f'Failed to decode file: {e}')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Base64ConverterApp()
    ex.show()
    sys.exit(app.exec())
