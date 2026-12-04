USAGE
- Download the VO2_relaxation_tool folder
- Double click on the VO2_relaxation_tool.exe
- The program should start working.

SYSTEM REQUIREMENTS OF THE TARGET PC
---------------------------------------
- Operating system: 64-bit Windows 10 or 11 (the .exe is built on Windows
  and works only on Windows; for Linux/macOS it has to be built there).
  The Windows version must be one that the Qt 6 / Python version used for
  the build supports (the build prefers Python 3.12).
- NI-VISA driver (National Instruments Virtual Instrument Software
  Architecture) installed.  This is the one thing that is NOT inside the
  folder: the program talks to the instruments through it.  Install
  "NI-VISA" (from ni.com) or NI MAX with the NI-VISA driver.  Without it
  the window opens, but Scan USB devices finds no instruments.
- Two free USB ports (one for the OWON oscilloscope, one for the Siglent
  generator), and the two USB cables.
- A normal desktop with a screen large enough for the window (the main window
  has four graphs; 1920 x 1080 is comfortable, smaller screens work with scaling).
- Write permission to the folder where the measurement files are saved
  (the program asks for it in the SAVE dialog).
- No internet connection, no administrator rights for running the program
  (administrator rights are only needed to install NI-VISA).
- If the antivirus or SmartScreen blocks the unsigned .exe ("unknown
  publisher"), choose "More info" -> "Run anyway", or ask the IT
  administrator to allow the folder.  PyInstaller programs are sometimes
  reported falsely by antivirus software.

Instrument settings (once per oscilloscope):
- OWON XDS3102A: Utility -> Function -> Output -> Device = USBTMC.
  (If this is not set, the program does not find the oscilloscope; after the
  second unsuccessful scan it shows a help window with these steps.)
- Siglent SDG1062X: USB Device (USBTMC) is used, no setting is needed.
- NOTHING may be connected to the AWG outputs while pressing Init AWG.