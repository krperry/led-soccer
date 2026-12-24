; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{C4535099-0318-54FC-94DE-E3435922A933}
AppName=LED Soccer
AppVersion={#AppVersion}
AppVerName=LED Soccer {#AppVersion}
DefaultDirName={autopf}\LED Soccer
DefaultGroupName=LED Soccer
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDSoccerSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDSoccer.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDSoccer\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Soccer"; Filename: "{app}\LEDSoccer.exe"
Name: "{autodesktop}\LED Soccer"; Filename: "{app}\LEDSoccer.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDSoccer.exe"; Description: "&Play LED Soccer now"; Flags: nowait postinstall skipifsilent
