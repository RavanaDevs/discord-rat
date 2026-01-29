# RAT - Remote Administration Tool

A dual-functionality application that combines a **Discord-based Remote Administration Tool (RAT)** with an intelligent **Clipboard Sequencer**. This project serves as a real-world example of undetectable reverse shells while providing practical clipboard management features.

## ⚠️ Educational Purpose

This project is created **strictly for educational purposes** to demonstrate:

- Discord bot integration for remote system control
- Advanced clipboard management techniques
- Python application architecture and modularization
- Secure configuration management

**Use responsibly and only on systems you own or have explicit permission to control.**

---

## 🚀 Features

### Discord RAT Module

- **Remote Command Execution**: Execute PowerShell commands remotely through Discord
- **File Retrieval**: Download files from the target system (up to 8MB)
- **Auto-Reconnection**: Automatically waits for internet connection and reconnects
- **Session Management**: Creates dedicated Discord channels per hostname
- **IP Tracking**: Reports external IP address on connection

### Clipboard Sequencer Module

- **Smart Copy/Paste**: Queue multiple clipboard items and paste them sequentially
- **Format Modes**:
  - `NORMAL` - Paste as-is
  - `PLAIN` - Remove newlines (single line)
  - `UPPER` - Convert to uppercase
  - `LOWER` - Convert to lowercase
- **Visual Feedback**: System tray icon with color-coded status
- **GUI Queue Manager**: View and manage clipboard history
- **Keyboard Shortcuts**: Quick access to all features

---

## 📁 Project Structure

```
RAT/
├── src/
│   ├── bot/
│   │   ├── __init__.py
│   │   └── client.py          # Discord bot implementation
│   ├── core/
│   │   ├── __init__.py
│   │   ├── clipboard.py       # Clipboard management logic
│   │   └── utils.py           # Utility functions (execute_cmd, internet check)
│   ├── gui/
│   │   ├── __init__.py
│   │   └── app.py             # Tkinter GUI and system tray
│   ├── __init__.py
│   └── config.py              # Configuration loading
├── .env                        # Environment variables (not in git)
├── .env.example               # Example configuration
├── .gitignore
├── main.py                    # Application entry point
├── pyproject.toml             # Project dependencies
└── README.md
```

---

## 🛠️ Installation

### Prerequisites

- Python 3.12 or higher
- [uv](https://github.com/astral-sh/uv) package manager
- Discord Bot Token ([Create one here](https://discord.com/developers/applications))

### Setup Steps

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd RAT
   ```

2. **Install dependencies**

   ```bash
   uv sync
   ```

3. **Configure environment**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your Discord bot token:

   ```ini
   DISCORD_TOKEN=your_discord_bot_token_here
   ```

4. **Run the application**
   ```bash
   uv run main.py
   ```

---

## 🎮 Usage

### Discord Bot Commands

Once the bot is running, it will create a channel in your Discord server named after the target machine's hostname.

| Command          | Description                | Example                       |
| ---------------- | -------------------------- | ----------------------------- |
| `<any command>`  | Execute PowerShell command | `ipconfig`                    |
| `get <filename>` | Download file from target  | `get C:\Users\Admin\file.txt` |
| `reset`          | Recreate/reconnect channel | `reset`                       |
| `--exit`         | Shutdown the RAT           | `--exit`                      |

### Clipboard Sequencer Shortcuts

| Shortcut       | Action                   |
| -------------- | ------------------------ |
| `Ctrl+C`       | Capture text to queue    |
| `Ctrl+V`       | Smart paste (sequential) |
| `Ctrl+Shift+R` | Reset clipboard queue    |
| `Ctrl+Alt+E`   | Enable/Disable tool      |
| `Ctrl+Alt+F`   | Change paste format      |

### System Tray Options

Right-click the tray icon to access:

- **Show Queue** - Open clipboard manager GUI
- **Enabled** - Toggle clipboard sequencer on/off
- **Paste Format** - Cycle through format modes
- **Exit** - Quit application

### Status Indicator Colors

The tray icon color indicates the current mode:

- 🟢 **Green** - Normal mode
- 🔵 **Blue** - Plain mode (removes newlines)
- 🟠 **Orange** - Upper case mode
- 🟣 **Purple** - Lower case mode
- 🔴 **Red** - Disabled

---

## 🔧 Technical Details

### Configuration Management

- Uses `python-dotenv` for environment variables
- Configuration validation on startup
- Separates sensitive data from code

### Discord Bot Architecture

- Uses `discord.py` library
- Maintains persistent PowerShell process for command execution
- Handles Discord message limits (2000 chars)
- File size checking (8MB limit for non-Nitro users)

### Clipboard Management

- Thread-safe queue implementation
- Global keyboard hooks via `keyboard` library
- Real-time GUI updates through callbacks
- Format transformation pipeline

### GUI/Tray Implementation

- Tkinter for queue viewer window
- Pystray for system tray integration
- PIL/Pillow for dynamic icon generation
- Multi-threaded architecture (GUI + Bot)

---

## 📦 Dependencies

Core dependencies (see `pyproject.toml`):

- `discord.py` - Discord bot framework
- `requests` - HTTP requests for IP fetching
- `keyboard` - Global keyboard hooks
- `pillow` - Image processing for tray icons
- `pyperclip` - Cross-platform clipboard access
- `pystray` - System tray integration
- `pywin32` - Windows API access
- `python-dotenv` - Environment variable management
- `aiohttp` - Async HTTP client

---

## 🔐 Security Considerations

1. **Token Protection**: Never commit your `.env` file or expose your Discord token
2. **Permissions**: Runs with elevated privileges due to keyboard hooks
3. **Command Execution**: All Discord messages in the bot channel are executed as PowerShell commands
4. **Network Traffic**: Bot communicates with Discord servers (encrypted via HTTPS/WSS)
5. **Persistence**: Not persistent by default - stops when closed

---

## 🐛 Troubleshooting

### Bot doesn't connect

- Verify your Discord token in `.env`
- Check internet connection
- Ensure bot has proper permissions in your Discord server

### Clipboard shortcuts not working

- Run with administrator privileges
- Check for conflicting keyboard shortcuts
- Verify `keyboard` library is installed correctly

### GUI not appearing

- Check system tray for the icon
- Right-click tray icon and select "Show Queue"

---

## 📄 License

This project is provided as-is for educational purposes. Use at your own risk and always comply with local laws and regulations.

---

## 🙏 Acknowledgments

Created as a demonstration of:

- Modular Python application design
- Discord bot integration patterns
- Advanced clipboard manipulation techniques
- Secure configuration management with environment variables

**Remember**: This is an educational tool. Always obtain proper authorization before using on any system.
