ការបំបាត់កំហុសនៅលើ macOS
========================

ការបំបាត់កំហុស Godot editor
---------------------------

ការភ្ជាប់កម្មវិធីបំបាត់កំហុសទៅកាន់ដំណើរការ macOS ដែលបានចុះហត្ថលេខា (signed) តម្រូវឱ្យមានសិទ្ធិ "com.apple.security.get-task-allow" ដែលមិនត្រូវបានបើកដំណើរការតាមលំនាំដើមទេ ព្រោះកម្មវិធីមិនអាចត្រូវបានបញ្ជាក់ (notarized) បានទេដរាបណាវាត្រូវបានបើកដំណើរការ។
ប្រសិនបើអ្នកចង់បំបាត់កំហុសកំណែផ្លូវការនៃកម្មវិធីកែសម្រួល វាគួរតែត្រូវបានចុះហត្ថលេខាឡើងវិញជាមួយនឹងសិទ្ធិត្រឹមត្រូវ។

បង្កើតឯកសារអត្ថបទ ``editor.entitlements`` ជាមួយនឹងខ្លឹមសារខាងក្រោម៖

.. code-block:: xml

    <?xml version="1.0" encoding="UTF-8"?>
    <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
    <plist version="1.0">
        <dict>
            <key>com.apple.security.cs.allow-dyld-environment-variables</key>
            <true/>
            <key>com.apple.security.cs.allow-jit</key>
            <true/>
            <key>com.apple.security.cs.allow-unsigned-executable-memory</key>
            <true/>
            <key>com.apple.security.cs.disable-executable-page-protection</key>
            <true/>
            <key>com.apple.security.cs.disable-library-validation</key>
            <true/>
            <key>com.apple.security.device.audio-input</key>
            <true/>
            <key>com.apple.security.device.camera</key>
            <true/>
            <key>com.apple.security.get-task-allow</key>
            <true/>
        </dict>
    </plist>

បន្ទាប់មកប្រើពាក្យបញ្ជាខាងក្រោមដើម្បីចុះហត្ថលេខាកម្មវិធីកែសម្រួលឡើងវិញ៖

::

    codesign -s - --deep --force --options=runtime --entitlements ./editor.entitlements ./path/to/Godot.app

ការបំបាត់កំហុសគម្រោងដែលបាននាំចេញ
--------------------------------

ដើម្បីអនុញ្ញាតការបំបាត់កំហុស សូមជ្រើសរើសសិទ្ធិ ``codesign\debugging`` (``com.apple.security.get-task-allow``) ក្នុងអំឡុងពេលនាំចេញ។ នៅពេលវាត្រូវបានជ្រើសរើស ការបញ្ជាក់ (notarization) មិនត្រូវបានគាំទ្រទេ ហើយគួរតែត្រូវបានបិទ។
