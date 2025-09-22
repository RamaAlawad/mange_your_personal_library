# Personal Library Manager 📚

A comprehensive Python-based library management system that allows you to organize, track, and analyze your personal book collection. The application provides both a command-line interface and a modern web interface built with Streamlit.

## Features

### Core Functionality
- **Add Books**: Easily add books with title, author, and category information
- **Data Persistence**: Save and load your library to/from JSON files
- **Search & Filter**: Find books by title, author, or category
- **Library Visualization**: View your collection statistics and category distributions

### Two User Interfaces
1. **Command Line Interface** (`main.py`): Traditional CLI for quick operations
2. **Web Interface** (`app.py`): Modern, interactive Streamlit application

### Analytics & Visualization
- Category distribution charts (pie charts and bar graphs)
- Author statistics and rankings
- Library growth tracking
- Interactive data exploration

### Export Options
- JSON format (native)
- CSV export for spreadsheet applications
- Excel export (with openpyxl)

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup
1. Clone the repository:
```bash
git clone https://github.com/yourusername/personal-library-manager.git
cd personal-library-manager
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface
Run the CLI version for quick book management:
```bash
python main.py
```

The CLI provides the following options:
1. Add a book
2. Save library to file
3. Load library from file
4. Visualize library by category
5. Display all books
6. Quit

### Web Interface (Recommended)
Launch the Streamlit web application:
```bash
streamlit run app.py
```

The web interface includes:
- **Add Book**: Form-based book entry with category suggestions
- **View Library**: Searchable table view of your collection
- **Analytics**: Interactive charts and statistics
- **Data Management**: Import/export and backup options

## File Structure

```
personal-library-manager/
├── main.py                 # Command-line interface
├── app.py                  # Streamlit web interface
├── library_operations.py   # Core library functions
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
└── library.json           # Data file (created automatically)
```

## Data Storage

Your library data is stored in `library.json` in the following format:
```json
[
  {
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "category": "Classic Literature"
  }
]
```

## Dependencies

- **streamlit**: Web application framework
- **pandas**: Data manipulation and analysis
- **matplotlib**: Static plotting library
- **plotly**: Interactive visualization library
- **openpyxl**: Excel file support (optional)

## Screenshots

### Web Interface
- Clean, modern design with sidebar navigation
- Real-time library statistics
- Interactive charts and data visualization
- Export functionality for multiple formats

### CLI Interface
- Simple menu-driven interface
- ASCII-based data visualization
- Quick book entry and management

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Future Enhancements

- [ ] Book rating system
- [ ] Reading status tracking (to-read, reading, completed)
- [ ] ISBN lookup integration
- [ ] Book cover image support
- [ ] Reading goals and progress tracking
- [ ] Book recommendations based on collection
- [ ] Multiple library support
- [ ] Cloud storage integration

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

If you encounter any issues or have suggestions for improvements, please:
1. Check the existing issues on GitHub
2. Create a new issue with detailed information
3. Include steps to reproduce any bugs

## Acknowledgments

- Built with Python and Streamlit
- Visualization powered by Plotly and Matplotlib
- Data handling with Pandas

---

**Happy Reading! 📖✨**