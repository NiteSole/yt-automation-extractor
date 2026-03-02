# 🎥 YouTube Media Downloader GUI

A modern, desktop-based graphical user interface (GUI) application built in Python that allows users to fetch, process, and convert YouTube URLs into high-quality MP4 (video) or MP3 (audio) files. 

This project demonstrates proficiency in asynchronous programming (multi-threading), frontend UI development, external API/library integration, and automated file system operations.

## ✨ Key Engineering Features

* **Modern GUI Architecture:** Built using `tkinter` and `ttkbootstrap` for a clean, responsive, and user-friendly interface.
* **Asynchronous Processing:** Implements Python's `threading` module to handle background downloads, ensuring the main GUI thread remains responsive during heavy network/processing operations.
* **Real-Time Progress Tracking:** Integrates `yt-dlp` progress hooks with a dynamic UI progress bar to provide real-time user feedback.
* **Advanced Media Processing:** Utilizes `yt-dlp` for robust metadata extraction and `ffmpeg` for high-quality audio extraction (192kbps MP3).
* **Automated File Management:** Intelligently handles file I/O by utilizing hidden temporary directories (`temp_downloads`) during processing, and securely moving the final compiled asset to the user's Desktop using the `shutil` and `os` modules.
* **PyInstaller Ready:** Code is structured with `sys._MEIPASS` handling, making it ready to be compiled into a standalone `.exe` executable with bundled dependencies.

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **Frontend:** `tkinter`, `ttkbootstrap` (Journal theme)
* **Backend/Extraction:** `yt-dlp`
* **Media Conversion:** `ffmpeg`
* **Core Libraries:** `threading`, `os`, `shutil`, `sys`

## 🚀 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)[Your-GitHub-Username]/yt-automation-extractor.git
   cd yt-automation-extractor
