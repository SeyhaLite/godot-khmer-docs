; Inno Setup 6 script for Godot Docs Khmer (Offline Edition)
; Build via:
;   iscc /DMyAppVersion=1.0.0 /DExePath=... /DHtmlDir=... /DOutDir=... installer.iss

#ifndef MyAppName
  #define MyAppName "Godot Docs Khmer"
#endif

#ifndef MyAppVersion
  #define MyAppVersion "1.0.0"
#endif

#ifndef MyAppPublisher
  #define MyAppPublisher "Godot Engine Khmer Documentation Contributors"
#endif

#ifndef MyAppExeName
  #define MyAppExeName "GodotDocsKhmer.exe"
#endif

#ifndef ExePath
  #define ExePath "..\..\dist\windows\staging\GodotDocsKhmer.exe"
#endif

#ifndef HtmlDir
  #define HtmlDir "..\..\_build\html"
#endif

#ifndef OutDir
  #define OutDir "..\..\dist\windows"
#endif

[Setup]
AppId={{8F4C2A1E-6B9D-4C3A-9E71-2D5B8A4F1C30}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\GodotDocsKhmer
DefaultGroupName={#MyAppName}
AllowNoIcons=yes
OutputDir={#OutDir}
OutputBaseFilename=godot-docs-khmer-setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
UninstallDisplayIcon={app}\{#MyAppExeName}
UninstallDisplayName={#MyAppName}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "{#ExePath}"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#HtmlDir}\*"; DestDir: "{app}\html"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{group}\{cm:UninstallProgram,{#MyAppName}}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
Type: filesandordirs; Name: "{app}\html"
