.. _doc_creating_applications:

ការបង្កើតកម្មវិធី
==================

Godot មានប្រព័ន្ធ UI ដែលភ្ជាប់មកជាមួយយ៉ាងទូលំទូលាយ ហើយទំហំចែកចាយដ៏តូចរបស់វាអាចធ្វើឱ្យវាក្លាយជាជម្រើសដ៏សមរម្យជំនួសឱ្យ framework ដូចជា Electron ឬ Qt។

ទំព័រនេះផ្តល់នូវគោលការណ៍ណែនាំសម្រាប់ការបង្កើតកម្មវិធីដែលមិនមែនជាហ្គេមជាមួយ Godot ក៏ដូចជាការណែនាំអំពីការអនុវត្តកិច្ចការទូទៅដើម្បីកែលម្អការរួមបញ្ចូលជាមួយប្រព័ន្ធប្រតិបត្តិការកុំព្យូទ័រ។

.. note::

    Godot គឺជាម៉ាស៊ីនហ្គេមជាចម្បង និងដំបូងគេបង្អស់។ នេះមានន័យថាការបង្កើតកម្មវិធីជាមួយ Godot គឺជាផលបន្ទាប់បន្សំនៃសំណុំមុខងាររបស់វា ហើយមិនមែនជាការផ្តោតអារម្មណ៍ចម្បងនៃការអភិវឌ្ឍន៍របស់វានោះទេ។

.. seealso::

    សូមពិនិត្យមើល `Material Maker <https://github.com/RodZill4/material-maker>`__ និង `Pixelorama <https://github.com/Orama-Interactive/Pixelorama>`__ សម្រាប់ឧទាហរណ៍នៃកម្មវិធី open source ដែលបង្កើតឡើងដោយប្រើ Godot។

ការអនុវត្តកិច្ចការទូទៅ
------------------------

ការបង្កើតបង្អួចច្រើន
^^^^^^^^^^^^^^^^^^^^^

*មុខងារនេះត្រូវបានគាំទ្រតែនៅលើ Windows, macOS និង Linux (X11/XWayland ប៉ុណ្ណោះ មិនមែននៅក្នុងរបៀប Wayland ដើមទេ)។*

បង្អួចបន្ថែមអាចត្រូវបានបង្កើតដោយប្រើណូដ :ref:`class_Window`។
បង្អួចអាចត្រូវបានផ្លាស់ទី ប្តូរទំហំ បង្រួមអប្បបរមា និងបិទដោយឯករាជ្យពីបង្អួចកម្មវិធីមេ។

ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកបិទបង្អួចមេ បង្អួចផ្សេងទៀតទាំងអស់ក៏នឹងត្រូវបិទផងដែរ ព្រោះការបិទបង្អួចមេនឹងបញ្ចប់ដំណើរការ (process)។ អ្នកអាចជៀសវាងបញ្ហានេះបានដោយការបង្រួមអប្បបរមាបង្អួចមេ កំណត់លក្ខណៈសម្បត្តិ :ref:`unfocusable <class_Window_property_unfocusable>` របស់វាទៅ ``true`` (ដើម្បីលាក់វាពី taskbar និង task switcher) បន្ទាប់មកបង្កើតណូដ Window បន្ថែមភ្លាមៗនៅពេលចាប់ផ្តើម។ សូមចងចាំថាត្រូវផ្តល់មធ្យោបាយផ្សេងទៀតសម្រាប់ចាកចេញពីកម្មវិធីក្នុងករណីនេះ ដូចជា :ref:`រូបតំណាង tray <doc_creating_applications_tray_icon>`។

ការកំណត់ដែនកំណត់ទំហំបង្អួច
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

កម្មវិធីភាគច្រើនអាចបង្ហាញបានត្រឹមត្រូវចាប់ពីទំហំបង្អួចអប្បបរមាជាក់លាក់មួយឡើងទៅប៉ុណ្ណោះ។ សម្រាប់ករណីប្រើប្រាស់ជាក់លាក់ជាងនេះ វាក៏អាចចង់កំណត់ទំហំបង្អួចអតិបរមាផងដែរ។

ដែនកំណត់ទំហំអាចត្រូវបានអនុវត្តដោយប្រើលក្ខណៈសម្បត្តិ :ref:`min_size <class_Window_property_min_size>` និង :ref:`max_size <class_Window_property_max_size>` នៅលើណូដ Window។
សូមចងចាំថាត្រូវគុណដែនកំណត់ទំហំទាំងនេះតាមកត្តាខ្នាត (scale factor) របស់កម្មវិធី (សូមមើល :ref:`doc_creating_applications_scaling_to_hidpi_displays` សម្រាប់ព័ត៌មានលម្អិត)។

.. tip::

    ជាការរំលឹក អ្នកអាចទាញយកណូដ Window ឫស (root) ដើម្បីកំណត់លក្ខណៈសម្បត្តិនៅលើវាដោយប្រើ :ref:`get_window() <class_Node_method_get_window>` នៅលើ Node ណាមួយ។

ការប្រើប្រាស់ប្រអប់ឯកសារដើមរបស់ប្រព័ន្ធ
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

*មុខងារនេះត្រូវបានគាំទ្រតែនៅលើ Windows, macOS, Linux និង Android ប៉ុណ្ណោះ។*

តាមលំនាំដើម Godot ប្រើប្រាស់ :ref:`class_FileDialog` ផ្ទាល់ខ្លួនរបស់វាសម្រាប់ប្រអប់ឯកសារ។
ទោះជាយ៉ាងណាក៏ដោយ អ្នកអាចប្រើប្រអប់ឯកសារដើមរបស់ប្រព័ន្ធប្រតិបត្តិការជំនួសវិញបាន។ ជាទូទៅ នេះត្រូវបានពេញចិត្តជាងដោយអ្នកប្រើប្រាស់ ព្រោះប្រអប់ឯកសារដើមរួមបញ្ចូលបានល្អជាមួយបរិយាកាសកុំព្យូទ័រ និងផ្តល់បទពិសោធន៍ដែលធ្លាប់ស្គាល់ជាង។

អ្នកអាចជ្រើសរើសប្រើប្រអប់ឯកសារដើមដោយបើកលក្ខណៈសម្បត្តិ :ref:`use_native_dialog <class_FileDialog_property_use_native_dialog>` នៅលើណូដ FileDialog។ នេះត្រូវតែធ្វើនៅលើណូដ FileDialog នីមួយៗដែលប្រើក្នុងគម្រោង ព្រោះមិនមានការកំណត់គម្រោង (project setting) ដើម្បីគ្រប់គ្រងឥរិយាបថនេះជាសកលនោះទេ។

.. figure:: img/creating_applications_native_file_dialog.webp
   :align: center
   :alt: ការប្រៀបធៀបរវាង FileDialog ស្តង់ដារ (ឆ្វេង) និងប្រអប់ឯកសារដើម (ស្តាំ) នៅលើ macOS

   ការប្រៀបធៀបរវាង FileDialog ស្តង់ដារ (ឆ្វេង) និងប្រអប់ឯកសារដើម (ស្តាំ) នៅលើ macOS

.. note::

    សូមមើល :ref:`ការពិពណ៌នាលក្ខណៈសម្បត្តិ <class_FileDialog_property_use_native_dialog>` សម្រាប់ព័ត៌មានលម្អិតអំពីការគាំទ្រវេទិកា។

    លើសពីនេះ នៅលើ macOS ប្រអប់ឯកសារដើមមិនត្រូវបានគាំទ្រទេនៅពេលដែល game embedding ត្រូវបានបើកនៅក្នុងកម្មវិធីកែសម្រួល។ ដើម្បីសាកល្បងមុខងារនេះនៅពេលដំណើរការគម្រោង សូមប្រាកដថាអ្នកបិទ game embedding ដោយប្តូរទៅអេក្រង់ :menu:`Game` ចុចរូបតំណាងខាងស្តាំបំផុតក្នុងរបារខាងលើ ហើយដោះធីក :menu:`Embed Game on Next Play`។

.. _doc_creating_applications_tray_icon:

ការបង្កើតរូបតំណាងនៅក្នុង system tray
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

*មុខងារនេះត្រូវបានគាំទ្រតែនៅលើ Windows និង macOS ប៉ុណ្ណោះ។*

អ្នកអាចបង្កើតរូបតំណាងមួយ ឬច្រើននៅក្នុង system tray (ត្រូវបានគេស្គាល់ផងដែរថាជាតំបន់ជូនដំណឹង) ដោយប្រើណូដ :ref:`class_StatusIndicator`។
បន្ថែមពីលើ tooltip ណូដនេះអាចភ្ជាប់ជាមួយណូដ :ref:`class_PopupMenu` ដើម្បីឱ្យម៉ឺនុយទម្លាក់ចុះ (dropdown) អាចបង្ហាញនៅពេលចុចរូបតំណាង។

StatusIndicator ក៏មានសញ្ញា :ref:`pressed <class_StatusIndicator_signal_pressed>` ដែលត្រូវបានបញ្ចេញនៅពេលរូបតំណាងត្រូវបានចុច។ ប្រើវាដើម្បីអនុវត្តសកម្មភាពដោយមិនបង្ហាញម៉ឺនុយទម្លាក់ចុះ ឬអនុវត្តសកម្មភាពផ្សេងៗគ្នាអាស្រ័យលើប៊ូតុងម៉ៅស៍ណាដែលត្រូវបានចុច។

បន្ទាប់ពីបង្កើតរូបតំណាង tray អ្នកក៏ប្រហែលជាចង់អនុវត្តឥរិយាបថ "បង្រួមអប្បបរមានៅពេលបិទ" (minimize on close)។ នេះមានន័យថានៅពេលអ្នកប្រើប្រាស់ព្យាយាមបិទកម្មវិធីដោយប្រើប៊ូតុង X របស់កម្មវិធីគ្រប់គ្រងបង្អួច វានឹងបង្រួមទៅក្នុង tray ជំនួសវិញ។ ដើម្បីធ្វើដូច្នេះ សូមភ្ជាប់ស្គ្រីបនេះទៅនឹង *ឈុត* :ref:`Autoload <doc_singletons_autoload>` ដែលមាន StatusIndicator ជាណូដឫស៖

::

    extends StatusIndicator

    # Disable this behavior when running from the editor with game embedding,
    # as it doesn't cooperate well.
    var tray_icon_supported = (
            DisplayServer.has_feature(DisplayServer.FEATURE_STATUS_INDICATOR)
            and not Engine.is_embedded_in_editor()
        )


    func _ready():
        visible = false

        if tray_icon_supported:
            get_tree().auto_accept_quit = false
            get_window().focus_entered.connect(
                    func():
                        # Hide the tray icon when the window gains focus,
                        # which means it was restored from its minimized state.
                        visible = false
                )
            pressed.connect(
                    func(_mouse_button, _position):
                        # Restore the application when the tray icon is clicked.
                        get_window().mode = Window.MODE_WINDOWED
                )


    func _notification(what):
        if not tray_icon_supported:
            return

        match what:
            NOTIFICATION_WM_CLOSE_REQUEST:
                get_window().mode = Window.MODE_MINIMIZED
                # Show the tray icon.
                visible = true


សូមមើល :ref:`doc_handling_quit_requests` សម្រាប់ព័ត៌មានលម្អិតអំពីការ override ឥរិយាបថនៅពេលអ្នកប្រើប្រាស់ព្យាយាមបិទកម្មវិធី។ នេះជាការសំខាន់ក្នុងការគ្រប់គ្រងនៅពេលអ្នកប្រើប្រាស់មានការផ្លាស់ប្តូរដែលមិនទាន់បានរក្សាទុក ដើម្បីជៀសវាងការបាត់បង់ទិន្នន័យ។

.. note::

    នៅពេលមានណូដ StatusIndicator ច្រើន លំដាប់របស់ពួកវានៅក្នុង system tray ត្រូវបានកំណត់ដោយលំដាប់ដែលពួកវាត្រូវបានបន្ថែមទៅក្នុង scene tree។

ការប្រើប្រាស់ម៉ឺនុយសកល (Global menu)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

*មុខងារនេះត្រូវបានគាំទ្រតែនៅលើ macOS ប៉ុណ្ណោះ។*

នៅលើ macOS កម្មវិធីអាចប្រើរបារម៉ឺនុយសកលរបស់ប្រព័ន្ធជំនួសឱ្យការបង្ហាញរបារម៉ឺនុយនៅខាងក្នុងបង្អួចកម្មវិធី។ នេះក៏ត្រូវបានគេហៅថា *ម៉ឺនុយដើម (native menu)* នៅក្នុង Godot ផងដែរ។

.. figure:: img/creating_applications_native_menu.webp
   :align: center
   :alt: ការប្រៀបធៀបរវាង MenuBar ស្តង់ដារ (ឆ្វេង), MenuBar ជាមួយ native popups (កណ្តាល) និង native menu (ស្តាំ) នៅលើ macOS

   ការប្រៀបធៀបរវាង MenuBar ស្តង់ដារ (ឆ្វេង), MenuBar ជាមួយ native popups (កណ្តាល) និង native menu (ស្តាំ) នៅលើ macOS

Godot គាំទ្រការបង្កើតម៉ឺនុយតាមរយៈណូដ :ref:`class_MenuBar` ដែលបង្ហាញកូន :ref:`class_PopupMenu` របស់វាជាម៉ឺនុយ។ អ្នកអាចបើកការគាំទ្រម៉ឺនុយសកលនៅលើណូដ MenuBar ជាក់លាក់មួយដោយបើកលក្ខណៈសម្បត្តិ :ref:`prefer_global_menu <class_MenuBar_property_prefer_global_menu>` របស់វានៅក្នុង inspector។ នៅលើ macOS វានឹងធ្វើឱ្យណូដ MenuBar បាត់ទៅ និងមិនយកទំហំឡើយ ដោយម៉ឺនុយរបស់វាត្រូវបានបង្ហាញនៅក្នុងរបារម៉ឺនុយសកលរបស់ប្រព័ន្ធជំនួសវិញ។
ប្រសិនបើលក្ខណៈសម្បត្តិនេះត្រូវបានបិទ ណូដ MenuBar នឹងបង្ហាញម៉ឺនុយរបស់វានៅខាងក្នុងបង្អួចកម្មវិធីដូចធម្មតា ប៉ុន្តែ native popups នៅតែត្រូវបានប្រើនៅពេលដែលប្រព័ន្ធប្រតិបត្តិការគាំទ្រ។

.. note::

    ម៉ឺនុយកម្មវិធី (ដែលមានឈ្មោះគម្រោងជាអក្សរដិត) ក៏ដូចជាម៉ឺនុយ :menu:`Window` និង :menu:`Help` តែងតែមានវត្តមាននៅលើ macOS។ អ្នកមិនគួរបន្ថែមម៉ឺនុយទាំងនេះទៅក្នុងម៉ឺនុយសកលដោយដៃឡើយ។

    នៅក្នុង Godot 4.6 និងថ្មីជាងនេះ អ្នកអាចបន្ថែមធាតុថ្មីនៅក្នុងម៉ឺនុយទាំងនេះដោយផ្លាស់ប្តូរលក្ខណៈសម្បត្តិ :ref:`system_menu_id <class_PopupMenu_property_system_menu_id>` នៅលើណូដ PopupMenu។ អ្នកអាចជ្រើសរើសរវាង **Application Menu** (ម៉ឺនុយដំបូងដែលមានឈ្មោះកម្មវិធីជាអក្សរដិត), **Window Menu**, **Help Menu** និង **Dock** (បង្ហាញនៅពេលចុចកណ្ដុរស្ដាំលើរូបតំណាងក្នុង Dock)។
    ធាតុម៉ឺនុយស្តង់ដារដែលមានស្រាប់នៅក្នុងម៉ឺនុយទាំងនោះនឹងត្រូវបានរក្សាទុក៖

    .. figure:: img/creating_applications_native_menu_window.webp
       :align: center
       :alt: ជម្រើសផ្ទាល់ខ្លួនដែលបានបន្ថែមទៅក្នុងម៉ឺនុយ Window របស់ប្រព័ន្ធនៅលើ macOS

       ជម្រើសផ្ទាល់ខ្លួនដែលបានបន្ថែមទៅក្នុងម៉ឺនុយ Window របស់ប្រព័ន្ធនៅលើ macOS

គម្រោងមួយអាចមានណូដ MenuBar ច្រើន។ ប្រសិនបើណូដ MenuBar ច្រើនមានលក្ខណៈសម្បត្តិ **Prefer Global Menu** ត្រូវបានបើក ជម្រើសម៉ឺនុយនឹងត្រូវបានបន្ថែមនៅសន្ទស្សន៍ (index) ដែលបានកំណត់ដោយលក្ខណៈសម្បត្តិ **Start Index** នៅពេលណូដ MenuBar ត្រូវបានបន្ថែមទៅក្នុង scene tree។ នេះអនុញ្ញាតឱ្យដាក់ម៉ឺនុយជាក់លាក់តាមបរិបទនៅចុងបញ្ចប់នៃរបារម៉ឺនុយ ដើម្បីឱ្យជម្រើសម៉ឺនុយដំបូងនៅនឹងកន្លែងនៅពេលដែលរបារម៉ឺនុយបន្ថែមត្រូវបានបន្ថែម ឬដកចេញ។

សម្រាប់ករណីប្រើប្រាស់កម្រិតខ្ពស់ជាងនេះ អ្នកក៏អាចប្រើ singleton :ref:`class_NativeMenu` ដោយផ្ទាល់ដោយមិនចាំបាច់ប្រើណូដ MenuBar ផងដែរ។

.. note::

    ការរួមបញ្ចូលម៉ឺនុយសកលមិនត្រូវបានគាំទ្រទេនៅពេលដែល game embedding ត្រូវបានបើកនៅក្នុងកម្មវិធីកែសម្រួល។ ដើម្បីសាកល្បងមុខងារនេះនៅពេលដំណើរការគម្រោង សូមប្រាកដថាអ្នកបិទ game embedding ដោយប្តូរទៅអេក្រង់ :menu:`Game` ចុចរូបតំណាងខាងស្តាំបំផុតក្នុងរបារខាងលើ ហើយដោះធីក :menu:`Embed Game on Next Play`។

ការប្រើប្រាស់ការតុបតែងផ្នែកខាងម៉ាស៊ីនភ្ញៀវ (Client-side decorations)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

*មុខងារនេះត្រូវបានគាំទ្រតែនៅលើ macOS ប៉ុណ្ណោះ។*

កម្មវិធីទំនើបជាច្រើនប្រើប្រាស់ *client-side decorations* (CSD) ជំនួសឱ្យការពឹងផ្អែកលើកម្មវិធីគ្រប់គ្រងបង្អួចរបស់ប្រព័ន្ធប្រតិបត្តិការដើម្បីគូររបារចំណងជើង និងស៊ុមបង្អួច (server-side decorations)។ នេះអនុញ្ញាតឱ្យមានរូបរាងដែលអាចប្ដូរតាមបំណងបានច្រើនជាងមុន និងការរួមបញ្ចូលកាន់តែប្រសើរជាមួយ UI របស់កម្មវិធី។

បច្ចុប្បន្ន Godot គាំទ្រតែ client-side decorations នៅលើ macOS ប៉ុណ្ណោះ។ នេះអាចត្រូវបានប្រើដោយបើកការកំណត់គម្រោង :ref:`display/window/size/extend_to_title <class_ProjectSettings_property_display/window/size/extend_to_title>`។

.. figure:: img/creating_applications_client_side_decoration.webp
   :align: center
   :alt: ការប្រៀបធៀបរវាងការតុបតែងបង្អួចស្តង់ដារ (ខាងលើ) និង client-side decorations (ខាងក្រោម) នៅលើ macOS

   ការប្រៀបធៀបរវាងការតុបតែងបង្អួចស្តង់ដារ (ខាងលើ) និង client-side decorations (ខាងក្រោម) នៅលើ macOS

បន្ទាប់ពីបើក client-side decorations ស៊ុមបង្អួចនឹងលែងបង្ហាញទៀតហើយ ហើយប៊ូតុងបង្រួម/ពង្រីក/បិទនឹងបង្ហាញជាស្រទាប់ត្រួតពីលើកម្មវិធី។
អ្នកត្រូវប្រាកដថាកម្មវិធីផ្តល់រឹមខាងលើគ្រប់គ្រាន់សម្រាប់ឱ្យប៊ូតុងបង្ហាញបានស្រួល ខណៈពេលដែលបង្ហាញចំណងជើងបង្អួចដោយប្រើណូដ Label ឬស្រដៀងគ្នា។

ដើម្បីសម្រប UI របស់អ្នកតាមលក្ខខណ្ឌថាតើ client-side decorations ត្រូវបានបើកឬអត់ សូមប្រើ :ref:`DisplayServer.has_feature <class_DisplayServer_method_has_feature>` ហើយពិនិត្យមើលតម្លៃបច្ចុប្បន្ននៃ :ref:`Window.extend_to_title <class_Window_property_extend_to_title>` (ដែលជាអ្វីដែលការកំណត់គម្រោងផ្លាស់ប្តូរ)៖

::

    func _ready():
        if DisplayServer.has_feature(FEATURE_EXTEND_TO_TITLE) and get_window().extend_to_title:
            # Adjust UI for client-side decorations (a MarginContainer node
            # can be useful here). Also set the window title to be displayed
            # according to the native window title.
            $WindowTitle.visible = true
            $WindowTitle.text = get_window().title
            if OS.is_debug_build():
                $WindowTitle.text += " (DEBUG)"

ដើម្បីដាក់ទីតាំងចំណងជើងបង្អួចឱ្យបានត្រឹមត្រូវ សូមពិចារណាប្រើ :ref:`DisplayServer.window_get_safe_title_margins() <class_DisplayServer_method_window_get_safe_title_margins>` ដែលត្រឡប់ Vector3 ដែល ``x`` គឺជារឹមខាងឆ្វេង ``y`` គឺជារឹមខាងស្តាំ (នឹងកើនឡើងនៅពេលប្រព័ន្ធប្រើការរៀបចំអក្សរពីស្តាំទៅឆ្វេង) ហើយ ``z`` គឺជាកម្ពស់។ លើសពីនេះ អ្នកអាចហៅ :ref:`DisplayServer.window_set_window_buttons_offset() <class_DisplayServer_method_window_set_window_buttons_offset>` ដើម្បីកែសម្រួលទីតាំងនៃប៊ូតុងបិទ/បង្រួម/ពង្រីក (ជាធម្មតាដើម្បីដាក់ពួកវានៅចំកណ្តាលបញ្ឈរ)។

.. figure:: img/creating_applications_client_side_decoration_margins.webp
    :align: center
    :alt: រឹមចំណងជើងសុវត្ថិភាពនៅពេលប្រើ client-side decorations នៅលើ macOS

    រឹមចំណងជើងសុវត្ថិភាពនៅពេលប្រើ client-side decorations នៅលើ macOS

.. note::

    នៅលើ macOS, client-side decorations មិនត្រូវបានគាំទ្រទេនៅពេលដែល game embedding ត្រូវបានបើកនៅក្នុងកម្មវិធីកែសម្រួល។ ដើម្បីសាកល្បងមុខងារនេះនៅពេលដំណើរការគម្រោង សូមប្រាកដថាអ្នកបិទ game embedding ដោយប្តូរទៅអេក្រង់ :menu:`Game` ចុចរូបតំណាងខាងស្តាំបំផុតក្នុងរបារខាងលើ ហើយដោះធីក :menu:`Embed Game on Next Play`។

ការបង្ហាញស្ថានភាពវឌ្ឍនភាពនៅលើ taskbar/Dock
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

*មុខងារនេះត្រូវបានគាំទ្រតែនៅលើ Windows និង macOS ប៉ុណ្ណោះ។*

កម្មវិធីអាចរាយការណ៍ស្ថានភាពវឌ្ឍនភាពទៅកាន់ប្រព័ន្ធប្រតិបត្តិការ ដែលអាចបង្ហាញនៅលើរូបតំណាង taskbar ឬ Dock។ ស្ថានភាពនេះរួមមានស្ថានភាព (សកម្ម, ផ្អាក, កំហុស) និងភាគរយនៃការបញ្ចប់។
វាអាចត្រូវបានប្រើដើម្បីបង្ហាញវឌ្ឍនភាព ខណៈពេលដែលអ្នកប្រើប្រាស់មិនបានផ្តោតលើកម្មវិធី។

.. figure:: img/creating_applications_progress_reporting.webp
    :align: center
    :alt: ការរាយការណ៍វឌ្ឍនភាពនៅក្នុង Dock នៅលើ macOS

    ការរាយការណ៍វឌ្ឍនភាពនៅក្នុង Dock នៅលើ macOS

នេះត្រូវបានសម្រេចជាញឹកញាប់ដោយការធ្វើសមកាលកម្មវឌ្ឍនភាពរបស់ណូដ :ref:`class_ProgressBar` ជាមួយនឹងវឌ្ឍនភាពដែលបានរាយការណ៍ទៅប្រព័ន្ធប្រតិបត្តិការ៖

::

    func set_progress(value, indeterminate = false):
        $ProgressBar.value = value
        $ProgressBar.indeterminate = indeterminate

        if $ProgressBar.indeterminate:
            get_window().set_taskbar_progress_state(DisplayServer.PROGRESS_STATE_INDETERMINATE)
        else:
            get_window().set_taskbar_progress_state(DisplayServer.PROGRESS_STATE_NORMAL)

        # The taskbar progress value must be between `0.0` and `1.0`
        # (values outside this range are clamped).
        # ProgressBar provides a `ratio` property that represents its current progress
        # as a value between `0.0` and `1.0`.
        get_window().set_taskbar_progress_value($ProgressBar.ratio)

មានស្ថានភាពវឌ្ឍនភាពជាច្រើន៖ គ្មានវឌ្ឍនភាព (លាក់របារវឌ្ឍនភាព), indeterminate, normal, paused, error។ សូមពិនិត្យមើលឯកសារយោង class សម្រាប់ព័ត៌មានលម្អិត។

អ្នកក៏អាចប្រើ :ref:`Window.request_attention() <class_Window_method_request_attention>` ដើម្បីធ្វើឱ្យបង្អួចលោតភ្លឹបភ្លែតៗនៅក្នុង taskbar (ឬលោតឡើងចុះក្នុង Dock នៅលើ macOS)។
ឧទាហរណ៍ វាអាចត្រូវបានប្រើដើម្បីទាក់ទាញចំណាប់អារម្មណ៍របស់អ្នកប្រើប្រាស់បន្ទាប់ពីប្រតិបត្តិការដ៏វែងមួយត្រូវបានបញ្ចប់។

.. note::

    ការរាយការណ៍វឌ្ឍនភាពមិនត្រូវបានគាំទ្រទេនៅពេលដែល game embedding ត្រូវបានបើកនៅក្នុងកម្មវិធីកែសម្រួល។ ដើម្បីសាកល្បងមុខងារនេះនៅពេលដំណើរការគម្រោង សូមប្រាកដថាអ្នកបិទ game embedding ដោយប្តូរទៅអេក្រង់ :menu:`Game` ចុចរូបតំណាងខាងស្តាំបំផុតក្នុងរបារខាងលើ ហើយដោះធីក :menu:`Embed Game on Next Play`។

ការផ្ញើការជូនដំណឹងលើកុំព្យូទ័រ (Toasts)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

*មុខងារនេះត្រូវបានគាំទ្រតែនៅលើ Windows និង macOS ប៉ុណ្ណោះ។ មានដំណោះស្រាយបណ្ដោះអាសន្នសម្រាប់ Linux។*

Godot អាចគ្រប់គ្រងការជូនដំណឹង toast នៅលើ Windows និង macOS ដោយប្រើ :ref:`DisplayServer.send_toast_notification() <class_DisplayServer_method_send_toast_notification>` និង :ref:`DisplayServer.hide_toast_notification() <class_DisplayServer_method_hide_toast_notification>`៖

.. figure:: img/creating_applications_toast_notification.webp
    :align: center
    :alt: ការជូនដំណឹង Toast នៅលើ Windows

    ការជូនដំណឹង Toast នៅលើ Windows

ឧទាហរណ៍ខាងក្រោមបង្កើត toast ដែលមានរូបតំណាងគម្រោងជារូបតំណាងជូនដំណឹង និងវិធីសាស្ត្រ callback ដែលបោះពុម្ពសារនៅពេលការជូនដំណឹងត្រូវបានចុច បិទចោល ឬបរាជ័យក្នុងការបង្កើត។ បន្ទាប់មក ការជូនដំណឹងត្រូវបានលាក់ 5 វិនាទីបន្ទាប់ពីត្រូវបានបង្កើត។

.. note::

    ការជូនដំណឹង toast អាចបរាជ័យក្នុងការបង្កើតក្រោមកាលៈទេសៈជាក់លាក់ ដូចជានៅពេលដែលការជូនដំណឹងត្រូវបានបិទដោយអ្នកប្រើប្រាស់សម្រាប់កម្មវិធី ឬនៅពេលដែលការជូនដំណឹងត្រូវបានផ្ញើញឹកញាប់ពេក។

::

    func _ready():
        # The returned value is the toast ID, which we can use to hide the notification later.
        var toast_id: int = DisplayServer.send_toast_notification(
                "Example toast title",
                "Example toast message.",
                preload("res://icon.svg"),
                func(id: int, status: DisplayServer.NotificationStatus):
                    print("Notification #%d pressed: %s" % [id, ["Activated", "Dismissed", "Failed"][status]])
        )

        await get_tree().create_timer(5.0)
        DisplayServer.hide_toast_notification(toast_id)

នៅលើ Linux អ្នកអាចប្រើឧបករណ៍បន្ទាត់ពាក្យបញ្ជា ``notify-send`` ដើម្បីផ្ញើការជូនដំណឹងលើកុំព្យូទ័រ៖

::

    func send_notification(title, text):
        if not OS.has_feature("linuxbsd"):
            # Use the official method for Windows and macOS.
            DisplayServer.send_toast_notification(title, text, null, Callable())
        else:
            var app_name = ProjectSettings.get_setting("application/config/name")
            if app_name.is_empty():
                app_name = "Unnamed Project"
            OS.execute("notify-send", ["--app-name", app_name, title, text])


    func _ready():
        send_notification("Success", "Operation completed successfully.")

ដំណោះស្រាយបណ្ដោះអាសន្ននេះមិនគាំទ្ររូបតំណាងផ្ទាល់ខ្លួន ឬ callback នៅពេលដែលការជូនដំណឹងត្រូវបានចុច ឬបិទចោលនោះទេ។

ការចងចាំទីតាំង និងទំហំបង្អួចឆ្លងកាត់សម័យប្រើប្រាស់
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Godot មិនមានការគាំទ្រភ្ជាប់មកជាមួយសម្រាប់ការចងចាំទីតាំង និងទំហំបង្អួចឆ្លងកាត់សម័យប្រើប្រាស់ទេ ប៉ុន្តែវាអាចត្រូវបានអនុវត្តដោយដៃដោយប្រើស្គ្រីប។
ឧទាហរណ៍មូលដ្ឋានដែលគាំទ្រការដំឡើងអេក្រង់ច្រើន គឺជា :ref:`Autoload <doc_singletons_autoload>` ដែលមានស្គ្រីបនេះ៖

::

    extends Node

    # Use a dedicated configuration file for the window state.
    # This way, the application's other configuration files are left
    # untouched and can be put in version control without unnecessary diffs
    # being produced.
    const CONFIG_WINDOW_PATH = "user://window.ini"

    var config_file = ConfigFile.new()


    func _enter_tree():
        config_file.load(CONFIG_WINDOW_PATH)

        # Do not restore previous window state if running from the editor
        # with game embedding enabled.
        if not Engine.is_embedded_in_editor():
            var window_screen = config_file.get_value("main", "screen", -1)
            if window_screen is int:
                get_window().current_screen = window_screen

            var window_mode = config_file.get_value("main", "mode", -1)
            if window_mode is Window.Mode:
                get_window().mode = window_mode

            var window_position = config_file.get_value("main", "position", -1)
            if window_position is Vector2i:
                get_window().position = window_position

            var window_size = config_file.get_value("main", "size", -1)
            if window_size is Vector2i:
                get_window().size = window_size


    func _exit_tree():
        # Save the current window state when the application is quit normally.
        # In a real world scenario, it's recommended to also save this information
        # regularly (e.g. with a Timer node), so that the window state can be
        # restored after a crash or when terminated externally.
        config_file.set_value("main", "screen", get_window().current_screen)
        config_file.set_value("main", "mode", get_window().mode)
        config_file.set_value("main", "position", get_window().position)
        config_file.set_value("main", "size", get_window().size)
        config_file.save(CONFIG_WINDOW_PATH)

.. note::

    ឧទាហរណ៍ខាងលើតាមដានតែទីតាំងរបស់បង្អួចមេប៉ុណ្ណោះ។
    នៅក្នុងកម្មវិធីដែលបង្កើតបង្អួចច្រើន អ្នកនឹងត្រូវរក្សាទុក និងផ្ទុកទីតាំង និងទំហំរបស់បង្អួចនីមួយៗដាច់ដោយឡែកពីគ្នា។

ការលាក់បង្អួចកំឡុងពេល splash screen
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

សម្រាប់កម្មវិធីមួយចំនួន វាអាចត្រូវបានពេញចិត្តជាងក្នុងការលាក់ splash screen ដើម្បីគូរ splash screen ផ្ទាល់ខ្លួនជាមួយរបារវឌ្ឍនភាពជំនួសវិញ (ឬសូម្បីតែគ្មាន splash screen ទាល់តែសោះ ប្រសិនបើកម្មវិធីបើកដំណើរការលឿន)។

Godot ខ្វះការគាំទ្រដើមសម្រាប់ការលាក់បង្អួចកំឡុងពេល splash screen ប៉ុន្តែអ្នកអាចសម្រេចវាបានដោយប្រើបង្អួចថ្លាតូចបំផុតមួយនៅក្នុងការកំណត់គម្រោង បន្ទាប់មកប្តូរទំហំបង្អួច និងបិទភាពថ្លា (transparency) នៅពេលឈុតមេត្រូវបានផ្ទុក។

ដើម្បីធ្វើដូច្នេះ ការកំណត់គម្រោងគួរតែត្រូវបានកំណត់រចនាសម្ព័ន្ធដូចខាងក្រោម៖

- :ref:`application/boot_splash/bg_color <class_ProjectSettings_property_application/boot_splash/bg_color>`
  កំណត់ទៅពណ៌ខ្មៅថ្លា (RGBA: 0, 0, 0, 0)។
- :ref:`application/boot_splash/show_image <class_ProjectSettings_property_application/boot_splash/show_image>`
  ត្រូវបានបិទ។
- :ref:`display/window/size/borderless <class_ProjectSettings_property_display/window/size/borderless>`
  ត្រូវបានបើក។
- :ref:`display/window/size/no_focus <class_ProjectSettings_property_display/window/size/no_focus>`
  ត្រូវបានបើក។
- :ref:`display/window/size/window_width_override <class_ProjectSettings_property_display/window/size/window_width_override>`
  កំណត់ទៅ ``1``។
- :ref:`display/window/size/window_height_override <class_ProjectSettings_property_display/window/size/window_height_override>`
  កំណត់ទៅ ``1``។
- :ref:`display/window/per_pixel_transparency/allowed <class_ProjectSettings_property_display/window/per_pixel_transparency/allowed>`
  ត្រូវបានបើក។
- :ref:`display/window/size/transparent <class_ProjectSettings_property_display/window/size/transparent>`
  ត្រូវបានបើក។
- :ref:`rendering/viewport/transparent_background <class_ProjectSettings_property_rendering/viewport/transparent_background>`
  ត្រូវបានបើក។

ស្គ្រីបនេះអាចត្រូវបានប្រើជា :ref:`Autoload <doc_singletons_autoload>` ដើម្បីស្តារការកំណត់ដើមឡើងវិញនៅពេល splash screen បង្ហាញចប់៖

::

    extends Node


    func _enter_tree():
        # Wait a frame to be rendered before restoring the window properties.
        # Otherwise, properties will be restored too early and the window border
        # will show up around a transparent window.
        await get_tree().process_frame

        get_viewport().transparent_bg = false
        get_window().transparent = false
        get_window().borderless = false
        get_window().size = Vector2i(1152, 648)

ការបង្ហាញកម្មវិធីជាស្រទាប់ត្រួតលើ (Overlay)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

វាអាចទៅរួចក្នុងការបង្ហាញបង្អួចកម្មវិធីជាស្រទាប់ត្រួតលើដែលស្ថិតនៅពីលើបង្អួចផ្សេងទៀត។ វាអាចមានប្រយោជន៍សម្រាប់កម្មវិធីដូចជា widget ឬកម្មវិធីតាមដានប្រព័ន្ធ។

ដើម្បីធ្វើដូច្នេះ សូមបើកការកំណត់គម្រោងខាងក្រោម **ទាំងអស់**៖

- :ref:`display/window/size/borderless <class_ProjectSettings_property_display/window/size/borderless>`
- :ref:`display/window/per_pixel_transparency/allowed <class_ProjectSettings_property_display/window/per_pixel_transparency/allowed>`
- :ref:`display/window/size/transparent <class_ProjectSettings_property_display/window/size/transparent>`
- :ref:`rendering/viewport/transparent_background <class_ProjectSettings_property_rendering/viewport/transparent_background>`
- :ref:`display/window/size/always_on_top <class_ProjectSettings_property_display/window/size/always_on_top>`
- :ref:`display/window/size/no_focus <class_ProjectSettings_property_display/window/size/no_focus>`

  - នេះការពារស្រទាប់ត្រួតលើមិនឱ្យទទួលការបញ្ចូលពីក្ដារចុច ហើយក៏លាក់ពី taskbar និង task switcher ផងដែរ។ ការបញ្ចូលពីម៉ៅស៍នៅតែអាចទទួលបានដោយស្រទាប់ត្រួតលើ (សូមមើលខាងក្រោម)។

សូមចងចាំថាត្រូវកំណត់ទីតាំង និងប្តូរទំហំបង្អួចដោយប្រើស្គ្រីប ព្រោះបង្អួចដែលគ្មានស៊ុម (borderless window) ជាទូទៅមិនអាចផ្លាស់ទីដោយអ្នកប្រើប្រាស់បានទេ។

ដើម្បីអនុញ្ញាតឱ្យការបញ្ចូលពីម៉ៅស៍ឆ្លងកាត់ទៅកម្មវិធីផ្ទៃខាងក្រោយ សូមកំណត់លក្ខណៈសម្បត្តិ :ref:`mouse_passthrough <class_Window_property_mouse_passthrough>` ទៅ ``true`` នៅលើ Window ដែលកំពុងត្រូវបានគូរជាស្រទាប់ត្រួតលើ។
អ្នកក៏អាចកំណត់ពហុកោណនៅក្នុង :ref:`mouse_passthrough_polygon <class_Window_property_mouse_passthrough_polygon>` ដើម្បីឱ្យតំបន់ជាក់លាក់នៅតែអាចចាប់យកការបញ្ចូលពីម៉ៅស៍នៅលើស្រទាប់ត្រួតលើបាន។

លើសពីនេះ អ្នកប្រហែលជាចង់កំណត់លក្ខណៈសម្បត្តិ :ref:`exclude_from_capture <class_Window_property_exclude_from_capture>` ទៅ ``true`` ដើម្បីការពារស្រទាប់ត្រួតលើមិនឱ្យបង្ហាញនៅក្នុងរូបថតអេក្រង់ ឬការថតអេក្រង់។
ការកំណត់នេះត្រូវបានអនុវត្តនៅលើ Windows និង macOS ប៉ុណ្ណោះ ហើយវាដំណើរការតាមលទ្ធភាពល្អបំផុត (best-effort) ដូច្នេះវាមិនគួរត្រូវបានប្រើជាវិធានការសុវត្ថិភាពដាច់ខាត ឬ DRM ឡើយ។

.. note::

    ការបង្ហាញជាស្រទាប់ត្រួតលើមិនត្រូវបានគាំទ្រទេនៅពេលដែល game embedding ត្រូវបានបើកនៅក្នុងកម្មវិធីកែសម្រួល។ ដើម្បីសាកល្បងមុខងារនេះនៅពេលដំណើរការគម្រោង សូមប្រាកដថាអ្នកបិទ game embedding ដោយប្តូរទៅអេក្រង់ :menu:`Game` ចុចរូបតំណាងខាងស្តាំបំផុតក្នុងរបារខាងលើ ហើយដោះធីក :menu:`Embed Game on Next Play`។

    លើសពីនេះ សូមចងចាំថាស្រទាប់ត្រួតលើមិនអាចបង្ហាញនៅពីលើកម្មវិធីផ្សេងទៀតបានទេ ប្រសិនបើកម្មវិធីនោះប្រើប្រាស់ exclusive fullscreen។ Borderless fullscreen ត្រូវតែប្រើជំនួសវិញដើម្បីឱ្យស្រទាប់ត្រួតលើអាចមើលឃើញបាន។

    ក៏មាន `បញ្ហាដែលបានដឹង <https://github.com/godotengine/godot/issues/76167>`__ ផងដែរជាមួយនឹងការបង្ហាញបង្អួចថ្លានៅលើ Windows ជាមួយការដំឡើង GPU កូនកាត់ (ដូចជា NVIDIA Optimus)។ ការប្តូរ renderer អាចជួយដោះស្រាយបញ្ហានេះបាន។

    នៅលើ Linux ជាមួយ X11 ភាពថ្លានឹងមិនដំណើរការទេ ប្រសិនបើអ្នកប្រើប្រាស់បានបិទ compositing នៅក្នុងការកំណត់កម្មវិធីគ្រប់គ្រងបង្អួច។

.. _doc_creating_applications_scaling_to_hidpi_displays:

ការធ្វើមាត្រដ្ឋានទៅអេក្រង់ hiDPI
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

អេក្រង់ទំនើបមានភាពខុសគ្នាខ្លាំងទាក់ទងនឹងដង់ស៊ីតេភីកសែល ដែលមានន័យថាកត្តាមាត្រដ្ឋានខុសគ្នាត្រូវបានត្រូវការជាញឹកញាប់ ដើម្បីធានាថាធាតុ UI អាចអានបាន។ កត្តាមាត្រដ្ឋានក៏អាចត្រូវបានផ្តល់ជូនជាការកែសម្រួលដោយដៃសម្រាប់អ្នកប្រើប្រាស់ ដើម្បីឱ្យកម្មវិធីនៅតែងាយស្រួលប្រើប្រាស់។

ការគាំទ្រគុណភាពបង្ហាញច្រើនរបស់ Godot គឺស័ក្តិសមបំផុតសម្រាប់ការធ្វើមាត្រដ្ឋានកម្មវិធីនៅពេលកំណត់រចនាសម្ព័ន្ធបានត្រឹមត្រូវ។ សូមអនុវត្តតាមការណែនាំនៅក្នុង :ref:`ផ្នែកកម្មវិធីមិនមែនហ្គេមនៃឯកសារគុណភាពបង្ហាញច្រើន <doc_multiple_resolutions_non_game_application>`។

.. note::

    បច្ចុប្បន្ន Godot គាំទ្រតែការអានកត្តាមាត្រដ្ឋានអេក្រង់ពីការកំណត់ OS នៅលើ macOS, Android និង Linux (Wayland ប៉ុណ្ណោះ)។
    នៅលើ Linux (X11) និង Windows អ្នកនឹងត្រូវផ្តល់ជម្រើសធ្វើមាត្រដ្ឋានដោយដៃសម្រាប់អ្នកប្រើប្រាស់ដើម្បីកែសម្រួលមាត្រដ្ឋាន UI តាមតម្រូវការ។

ការរួមបញ្ចូលកម្មវិធីអានអេក្រង់ (Screen reader)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

កម្មវិធីអានអេក្រង់អនុញ្ញាតឱ្យជនពិការភ្នែកប្រើប្រាស់កម្មវិធីដោយការអានធាតុ UI និងផ្តល់នូវការគ្រប់គ្រងការរុករក។
អេក្រង់អក្សរស្ទាប (Braille displays) គឺជាវិធីសាស្ត្រមួយទៀតដែលពឹងផ្អែកលើព័ត៌មានភាពងាយស្រួលប្រើប្រាស់ដើម្បីដំណើរការបានត្រឹមត្រូវ។

Godot បើកការគាំទ្រកម្មវិធីអានអេក្រង់ដោយស្វ័យប្រវត្តិ ប្រសិនបើកម្មវិធីអានអេក្រង់ត្រូវបានរកឃើញថាកំពុងដំណើរការ។ នេះអាចត្រូវបានកំណត់រចនាសម្ព័ន្ធនៅក្នុង Project Settings ដោយប្រើ :ref:`accessibility/general/accessibility_support <class_ProjectSettings_property_accessibility/general/accessibility_support>` ដើម្បីបិទវានៅក្នុងស្ថានភាពដែលមិនចង់បាន។ វាក៏អាចត្រូវបានបើកដោយបង្ខំផងដែរ ដែលមានប្រយោជន៍នៅពេលប្រើឧបករណ៍បំបាត់កំហុសភាពងាយស្រួលប្រើប្រាស់ដែលមិនត្រូវបានស្គាល់ថាជាកម្មវិធីអានអេក្រង់ដោយ Godot។

Godot ប្រើប្រាស់បណ្ណាល័យ `AccessKit <https://accesskit.dev/>`__ សម្រាប់ការរួមបញ្ចូលកម្មវិធីអានអេក្រង់។

.. tip::

    ដោយសារការគាំទ្រកម្មវិធីអានអេក្រង់ប្រើប្រាស់កម្មវិធីអានអេក្រង់ខ្លួនឯងដើម្បីចាក់សំឡេង (ជាជាងគម្រោង Godot) វានឹងដំណើរការទោះបីជាកម្មវិធីបញ្ជាសំឡេងត្រូវបានកំណត់ទៅ ``Dummy`` នៅក្នុងការកំណត់គម្រោងដូចបានរៀបរាប់ខាងក្រោមក៏ដោយ។

វាត្រូវបានណែនាំយ៉ាងខ្លាំងឱ្យសាកល្បងកម្មវិធីរបស់អ្នកជាមួយកម្មវិធីអានអេក្រង់ពេញនិយមនៅលើវេទិកាគោលដៅរបស់អ្នក ដើម្បីធានាបាននូវបទពិសោធន៍អ្នកប្រើប្រាស់ដ៏ល្អសម្រាប់ជនពិការភ្នែក។ ឧទាហរណ៍រួមមាន `NVDA <https://www.nvaccess.org/download/>`__ នៅលើ Windows, `VoiceOver <https://www.apple.com/accessibility/features/?vision>`__ នៅលើ macOS និង `Orca <https://help.gnome.org/orca/>`__ នៅលើ Linux។

ដើម្បីឱ្យការគាំទ្រកម្មវិធីអានអេក្រង់ឈានដល់កម្រិតល្អនៃការប្រើប្រាស់ តម្រូវឱ្យមានការងារច្រើន។ អ្នកត្រូវកំណត់ស្លាកភាពងាយស្រួលប្រើប្រាស់ដោយប្រើលក្ខណៈសម្បត្តិ :ref:`Control.accessibility_name <class_Control_property_accessibility_name>` និង :ref:`Control.accessibility_description <class_Control_property_accessibility_description>` ហើយធានាថា UI ហូរតាមលំដាប់ឡូជីខលនៅពេលអានដោយកម្មវិធីអានអេក្រង់។

.. seealso::

    សូមមើលផងដែរ :ref:`doc_text_to_speech` សម្រាប់មុខងារ text-to-speech ដែលដាច់ដោយឡែកពីកម្មវិធីអានអេក្រង់។

ការកំណត់គម្រោងដែលបានណែនាំ
---------------------------

ការរួមបញ្ចូលលើកុំព្យូទ័រ (Desktop integration)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

ដើម្បីអនុញ្ញាតឱ្យកម្មវិធីរួមបញ្ចូលបានកាន់តែប្រសើរជាមួយបរិយាកាសកុំព្យូទ័រ អ្នកអាចកំណត់ការកំណត់គម្រោងទាំងនេះដូចខាងក្រោម៖

- បើក :ref:`application/config/use_custom_user_dir <class_ProjectSettings_property_application/config/use_custom_user_dir>`
  ហើយកំណត់ :ref:`application/config/custom_user_dir_name <class_ProjectSettings_property_application/config/custom_user_dir_name>`
  ទៅជាឈ្មោះសមរម្យសម្រាប់កម្មវិធីរបស់អ្នក។ នេះធានាថាការកំណត់ និងឯកសាររបស់អ្នកប្រើប្រាស់ត្រូវបានរក្សាទុកក្នុងថតឯកសារជាក់លាក់មួយជំនួសឱ្យ :ref:`ថតឯកសារ Godot លំនាំដើម <doc_data_paths_accessing_persistent_user_data>`។
  តាមទម្លាប់ វាជាគំនិតល្អក្នុងការប្រើអក្សរធម្មតានៅលើ Windows (ឧ. ``Application Name``) និង kebab-case (ឧ. ``application-name``) នៅលើ macOS និង Linux។

- កំណត់រចនាសម្ព័ន្ធរូបតំណាងដើមដែលត្រូវគ្នានឹងគោលការណ៍ណែនាំរចនារបស់ប្រព័ន្ធប្រតិបត្តិការដោយប្រើ :ref:`application/config/windows_native_icon <class_ProjectSettings_property_application/config/windows_native_icon>` (ក្នុងទម្រង់ ICO) និង :ref:`application/config/macos_native_icon <class_ProjectSettings_property_application/config/macos_native_icon>` (ក្នុងទម្រង់ ICNS)។ តាមលំនាំដើម Godot នឹងបង្កើតរូបតំណាងដើមដោយស្វ័យប្រវត្តិដោយផ្អែកលើរូបតំណាងគម្រោង ប៉ុន្តែនេះមិនតែងតែល្អបំផុតនោះទេ។

  - នៅលើ Windows ការប្រើប្រាស់ឯកសារ ICO ដែលរចនាដោយដៃអនុញ្ញាតឱ្យអ្នកប្រើរូបតំណាងផ្សេងៗគ្នាសម្រាប់គុណភាពបង្ហាញផ្សេងៗគ្នា។ វាអាចត្រូវបានប្រើដើម្បីបង្កើតការរចនាពិសេសនៅគុណភាពបង្ហាញទាបសម្រាប់ភាពងាយស្រួលមើលកាន់តែប្រសើរ។

  - macOS មាន `គោលការណ៍ណែនាំរូបតំណាងកម្មវិធី <https://developer.apple.com/design/human-interface-guidelines/app-icons/>`__ ដែលខុសគ្នាខ្លាំងពីវេទិកាផ្សេងទៀត។
    ការប្រើប្រាស់ការរចនារូបតំណាងដើមដែលកែសម្រួលជាពិសេសធានាថាកម្មវិធីសមនឹងបរិយាកាសកុំព្យូទ័ររបស់វាកាន់តែប្រសើរ។

- បិទ :ref:`display/window/subwindows/embed_subwindows <class_ProjectSettings_property_display/window/subwindows/embed_subwindows>` ដើម្បីឱ្យបង្អួចបន្ថែមប្រើប្រាស់ theme របស់ប្រព័ន្ធប្រតិបត្តិការ ហើយត្រូវបានមើលឃើញថាជាបង្អួចប្រព័ន្ធប្រតិបត្តិការដើម។

ប្រសិទ្ធភាព (Performance)
^^^^^^^^^^^^^^^^^^^^^^^^^

នេះគឺជាការកំណត់គម្រោងមួយចំនួនដែលអ្នកអាចប្រើដើម្បីកាត់បន្ថយការប្រើប្រាស់ CPU, GPU និងអង្គចងចាំ៖

- ប្រើ Compatibility renderer ប្រសិនបើអ្នកមិនត្រូវការមុខងារដែលមានតែនៅក្នុង Forward+ ឬ Mobile។ Compatibility renderer មានតម្រូវការផ្នែករឹងទាបជាង ហើយជាទូទៅបើកដំណើរការលឿនជាង ដែលធ្វើឱ្យវាក្លាយជាជម្រើសប្រសើរជាងសម្រាប់កម្មវិធី។
  ការបង្កើតបង្អួចថ្មីក៏លឿនជាងជាមួយ renderer នេះដែរ។

- បើក :ref:`application/run/low_processor_mode <class_ProjectSettings_property_application/run/low_processor_mode>` ដើម្បីកាត់បន្ថយការប្រើប្រាស់ CPU និង GPU។ នេះធ្វើឱ្យគម្រោងគូរស៊ុម (render frame) តែនៅពេលដែលអ្វីមួយនៅលើអេក្រង់បានផ្លាស់ប្តូរប៉ុណ្ណោះ។

  - សូមចំណាំថានៅក្នុងករណីជាក់លាក់មួយចំនួន គម្រោងត្រូវគូរឡើងវិញជាបន្តបន្ទាប់ (ឧ. ប្រសិនបើ animation ឬ shader ដែលប្រើ ``TIME`` អាចមើលឃើញ)។ នេះនឹងបណ្តាលឱ្យប្រើប្រាស់ថាមពលខ្លាំងប្រសិនបើធ្វើក្នុងរយៈពេលយូរ ដែលនាំឱ្យថយចុះអាយុកាលថ្ម និងកើនឡើងសំឡេងកង្ហារ។
    ដើម្បីដោះស្រាយបញ្ហាស្ថានភាពដែលគម្រោងគូរឡើងវិញជាបន្តបន្ទាប់ អ្នកអាចបើក :menu:`Debug > Debug Canvas Item Redraws` នៅផ្នែកខាងលើនៃកម្មវិធីកែសម្រួល បន្ទាប់មកដំណើរការគម្រោង។ តំបន់ដែលត្រូវបានគូរឡើងវិញនឹងត្រូវបានបន្លិចជាពណ៌ក្រហមរយៈពេលមួយវិនាទី។ ពណ៌បន្លិច និងរយៈពេលអាចត្រូវបានកែសម្រួលដោយប្រើការកំណត់គម្រោង :ref:`debug/canvas_items/debug_redraw_time <class_ProjectSettings_property_debug/canvas_items/debug_redraw_time>` និង :ref:`debug/canvas_items/debug_redraw_color <class_ProjectSettings_property_debug/canvas_items/debug_redraw_color>`។

  - អត្រាស៊ុមអតិបរមាដែលកម្មវិធីអាចគូរបានត្រូវបានកំណត់ដោយ :ref:`application/run/low_processor_mode_sleep_usec <class_ProjectSettings_property_application/run/low_processor_mode_sleep_usec>`។
    តម្លៃនេះត្រូវបានបង្ហាញជាមីក្រូវិនាទីក្នុងមួយស៊ុម ដូច្នេះ FPS អតិបរមាអាចរកបានដោយប្រើរូបមន្ត ``1000000.0 / sleep_usec``។ តាមលំនាំដើម វាត្រូវបានកំណត់ទៅ ``6900`` ដែលត្រូវនឹងអតិបរមាប្រហែល 145 FPS។ អ្នកអាចបង្កើនតម្លៃនេះដើម្បីកាត់បន្ថយការប្រើប្រាស់ CPU និង GPU បន្ថែមទៀត ដោយត្រូវប្តូរនឹងបទពិសោធន៍ដែលរលូនតិចជាងមុន។

- បិទ :ref:`display/window/energy_saving/keep_screen_on <class_ProjectSettings_property_display/window/energy_saving/keep_screen_on>` ដើម្បីឱ្យអេក្រង់អាចបិទទៅតាមការកំណត់ថាមពលរបស់ប្រព័ន្ធប្រតិបត្តិការនៅពេលកម្មវិធីនៅទំនេរ។ ឥរិយាបថនេះជាធម្មតាមិនចង់បាននៅក្នុងហ្គេមទេ (ឧ. នៅពេលមើល cutscenes) ប៉ុន្តែនៅក្នុងកម្មវិធី យើងចង់ឱ្យអេក្រង់បិទដើម្បីសន្សំសំចៃថាមពលនៅពេលអ្នកប្រើប្រាស់មិនបានប្រើប្រាស់កម្មវិធីយ៉ាងសកម្ម។

- កំណត់ :ref:`audio/driver/driver <class_ProjectSettings_property_audio/driver/driver>` ទៅ ``Dummy`` *(ប្រកាន់អក្សរធំតូច)* ប្រសិនបើកម្មវិធីរបស់អ្នកមិនត្រូវការការបញ្ចេញ ឬបញ្ចូលសំឡេង។ នេះការពារម៉ាស៊ីនបម្រើសំឡេងពីការចាប់ផ្តើម ដែលជួយសន្សំសំចៃធនធាន CPU និងអង្គចងចាំមួយចំនួន។ នេះក៏ការពារកម្មវិធីមិនឱ្យបង្ហាញនៅក្នុងបញ្ជីកម្មវិធីដែលកំពុងចាក់សំឡេងនៅក្នុង audio mixer របស់ប្រព័ន្ធប្រតិបត្តិការផងដែរ។ នៅលើ macOS នេះក៏ធានាថាកម្មវិធីមិនរារាំងឧបករណ៍ពីការចូល sleep ឡើយ។

- កំណត់ :ref:`physics/2d/physics_engine <class_ProjectSettings_property_physics/2d/physics_engine>` និង :ref:`physics/3d/physics_engine <class_ProjectSettings_property_physics/3d/physics_engine>` ទៅ ``Dummy`` ប្រសិនបើកម្មវិធីរបស់អ្នកមិនត្រូវការការក្លែងធ្វើរូបវិទ្យា (រួមទាំង object picking)។ នេះការពារម៉ាស៊ីនបម្រើរូបវិទ្យាពីការចាប់ផ្តើម ដែលជួយសន្សំសំចៃធនធាន CPU និងអង្គចងចាំ។ នេះក៏អនុញ្ញាតឱ្យ :ref:`កម្មវិធីកែសម្រួលការកំណត់រចនាសម្ព័ន្ធចងក្រងម៉ាស៊ីន <doc_engine_compilation_configuration_editor>` រកឃើញដោយស្វ័យប្រវត្តិនូវការពិតដែលថាគម្រោងមិនប្រើរូបវិទ្យា។

- ពិចារណាកំណត់ :ref:`display/window/vsync/vsync_mode <class_ProjectSettings_property_display/window/vsync/vsync_mode>` ទៅ **Disabled** ដើម្បីកាត់បន្ថយការយឺតយ៉ាវនៃការបញ្ចូល (input lag)។ នេះមានប្រយោជន៍ជាពិសេសនៅក្នុងគម្រោងដែលរសើបនឹងភាពយឺតយ៉ាវ ដូចជាកម្មវិធីគូររូប។
  វាអាចបង្កើនការប្រើប្រាស់ថាមពល និងបណ្តាលឱ្យមាន screen tearing ដូច្នេះវាត្រូវបានណែនាំឱ្យផ្តល់ជម្រើសសម្រាប់អ្នកប្រើប្រាស់ក្នុងការបើក/បិទ V-Sync តាមតម្រូវការ។

ទូរស័ព្ទចល័ត (Mobile)
^^^^^^^^^^^^^^^^^^^^^

នៅពេលរចនាកម្មវិធីសម្រាប់វេទិកាទូរស័ព្ទចល័ត មានការកំណត់ជាច្រើនដែលអ្នកអាចបើកដើម្បីកែលម្អភាពងាយស្រួលប្រើប្រាស់៖

**Android:**

- បើក :ref:`input_devices/pointing/android/enable_long_press_as_right_click <class_ProjectSettings_property_input_devices/pointing/android/enable_long_press_as_right_click>`
  ដើម្បីអនុញ្ញាតឱ្យអ្នកប្រើប្រាស់អនុវត្តសកម្មភាពចុចកណ្ដុរស្ដាំដោយប្រើកាយវិការចុចឱ្យជាប់ (long press)។

- បើក :ref:`input_devices/pointing/android/enable_pan_and_scale_gestures <class_ProjectSettings_property_input_devices/pointing/android/enable_pan_and_scale_gestures>`
  ដើម្បីអនុញ្ញាតឱ្យអ្នកប្រើប្រាស់រំកិល និងពង្រីកបង្រួមដោយប្រើកាយវិការប៉ះ។ នេះនឹងក្លែងធ្វើព្រឹត្តិការណ៍ :ref:`class_InputEventPanGesture` និង :ref:`class_InputEventMagnifyGesture` ដែលអាចត្រូវបានគ្រប់គ្រងនៅក្នុងកូដគម្រោងរបស់អ្នក ហើយជាធម្មតាត្រូវបានបញ្ចេញដោយ trackpad របស់កុំព្យូទ័រយួរដៃ។

- បិទ :menu:`Screen > Immersive Mode` នៅក្នុង Android export preset ដើម្បីបង្ហាញរបារស្ថានភាពប្រព័ន្ធ និងរបាររុករកខណៈពេលដែលកម្មវិធីកំពុងសកម្ម។
  លើសពីនេះ បើក :menu:`Screen > Edge to Edge` ដើម្បីធ្វើឱ្យរបារស្ថានភាព និងរូបតំណាងរុករកមានភាពថ្លាព្រាលៗ ហើយគូរនៅពីលើកម្មវិធី។ ប្រសិនបើអ្នកធ្វើដូច្នេះ សូមប្រាកដថាកម្មវិធីរបស់អ្នកទុកទំហំទំនេរគ្រប់គ្រាន់សម្រាប់របារស្ថានភាព និងរូបតំណាងរុករក។ អ្នកអាចប្រើ :ref:`DisplayServer.get_display_safe_area <class_DisplayServer_method_get_display_safe_area>` និង :ref:`DisplayServer.get_display_cutouts <class_DisplayServer_method_get_display_cutouts>` ដើម្បីសាកសួរតំបន់ដែលកម្មវិធីរបស់អ្នកអាចគូរដោយសុវត្ថិភាព។

**iOS:**

- បិទ :ref:`display/window/ios/hide_home_indicator <class_ProjectSettings_property_display/window/ios/hide_home_indicator>`
  ដើម្បីបង្ហាញ home indicator នៅពីលើកម្មវិធី។

- បិទ :ref:`display/window/ios/hide_status_bar <class_ProjectSettings_property_display/window/ios/hide_status_bar>`
  ដើម្បីរក្សារបារស្ថានភាពឱ្យមើលឃើញនៅពេលកម្មវិធីកំពុងសកម្ម។

- បិទ :ref:`display/window/ios/suppress_ui_gesture <class_ProjectSettings_property_display/window/ios/suppress_ui_gesture>`
  ដើម្បីអនុញ្ញាតឱ្យកាយវិការ UI ដំណើរការភ្លាមៗ ដោយមិនតម្រូវឱ្យធ្វើវាពីរដង។

ការបន្ថែម Unit tests
--------------------

នៅក្នុងកម្មវិធីមួយ ជារឿយៗវាមានតម្លៃជាងក្នុងការមានការដំឡើង `unit testing <https://en.wikipedia.org/wiki/Unit_testing>`__ បើប្រៀបធៀបទៅនឹងហ្គេម។ នេះអាចត្រូវបានប្រើដើម្បីចាប់យកបញ្ហាថយក្រោយ (regressions) ដោយស្វ័យប្រវត្តិ ដែលងាយស្រួលធ្វើជាងនៅក្នុងសេណារីយ៉ូកម្មវិធីដែលតក្កវិជ្ជាអាចបំបែកចេញពីគ្នាបានយ៉ាងស្អាត។

GDScript មិនមាន unit testing framework ដែលភ្ជាប់មកជាមួយទេ ប៉ុន្តែមាន plugin ជាច្រើនសម្រាប់ unit testing ដែលថែទាំដោយសហគមន៍៖

- `Gut <https://github.com/bitwes/Gut>`__
- `GdUnit4 <https://github.com/godot-gdunit-labs/gdUnit4>`__ (គាំទ្រ C# ផងដែរ)

ជាមួយ C# និង GDExtension (C++, Rust ។ល។) អ្នកអាចប្រើ testing framework ស្តង់ដារដូចជា NUnit ឬ `doctest <https://github.com/doctest/doctest>`__។

ការបង្កើនប្រសិទ្ធភាពទំហំចែកចាយ
--------------------------------

ដោយសារកម្មវិធីមិនមែនហ្គេមជាទូទៅជៀសវាងការប្រើប្រាស់ផ្នែកធំៗនៃម៉ាស៊ីនហ្គេម ដូចជាមុខងារសំឡេង 2D ឬ 3D អ្នកអាចចងក្រង export template ដែលបានបង្កើនប្រសិទ្ធភាពដើម្បីកាត់បន្ថយទំហំឯកសាររបស់វា។ នេះក៏នឹងកែលម្អពេលវេលាចាប់ផ្តើមផងដែរ ជាពិសេសនៅលើវេទិកាគេហទំព័រដែលទំហំ binary ត្រូវបានភ្ជាប់ដោយផ្ទាល់ទៅនឹងល្បឿនចាប់ផ្តើម។

ការកាត់បន្ថយទំហំជារឿយៗមានសារៈសំខាន់ (ធៀបនឹងទំហំគម្រោង) ព្រោះកម្មវិធីមានទ្រព្យសម្បត្តិធំៗតិចជាងបើធៀបនឹងហ្គេម។
សូមមើល :ref:`doc_optimizing_for_size` សម្រាប់ព័ត៌មានបន្ថែមអំពីរបៀបធ្វើរឿងនេះ។

ការបង្កើតការចែកចាយឯកសារប្រតិបត្តិការតែមួយ (Single-executable)
------------------------------------------------------------------

តាមលំនាំដើម Godot បង្កើតឯកសារ PCK ដែលមានទិន្នន័យគម្រោងនៅជាប់នឹងឯកសារប្រតិបត្តិការ (executable)។ នេះមានន័យថាប្រសិនបើឯកសារប្រតិបត្តិការត្រូវបានផ្លាស់ទីដោយមិនបានផ្លាស់ទីឯកសារ PCK ក្នុងពេលតែមួយ កម្មវិធីនឹងមិនដំណើរការទេ។ នេះមិនល្អសម្រាប់កម្មវិធីទេ ដែលកាន់តែត្រូវបានចែកចាយជាឯកសារប្រតិបត្តិការតែមួយ។

ដើម្បីធ្វើឱ្យកម្មវិធីមានផ្ទុកអ្វីៗគ្រប់យ៉ាងនៅក្នុងឯកសារប្រតិបត្តិការតែមួយ អ្នកអាចបើក **Embed PCK** នៅក្នុងជម្រើស export preset។ នេះនឹងបង្កប់ទិន្នន័យ PCK នៅខាងក្នុងឯកសារប្រតិបត្តិការ ដូច្នេះកម្មវិធីអាចត្រូវបានផ្លាស់ទីទៅវិញទៅមកដោយមិនខូច។ នេះក៏ធ្វើឱ្យវាអាចទៅរួចក្នុងការដំណើរការកម្មវិធីដោយផ្ទាល់ពីបណ្ណសារ ZIP ដោយមិនចាំបាច់ពន្លាវាជាមុន។

.. note::

    ការបង្កប់ PCK មានដែនកំណត់ទំហំអាស្រ័យលើវេទិកា។ កម្មវិធីដែលមានទំហំធំខ្លាំង (ច្រើន GB) អាចនឹងមិនអាចប្រើមុខងារនេះនៅលើគ្រប់វេទិកាទាំងអស់បានទេ។
    សូមពិនិត្យមើលឯកសារ export សម្រាប់វេទិកាគោលដៅដើម្បីទទួលបានព័ត៌មានលម្អិតបន្ថែម។

ការបង្កើតកម្មវិធីចល័ត (Portable applications)
----------------------------------------------

កម្មវិធីមួយត្រូវបានគេហៅថា *portable* នៅពេលដែលវាអាចដំណើរការដោយមិនចាំបាច់ដំឡើង ហើយនៅពេលដែលការកំណត់រចនាសម្ព័ន្ធរបស់វាត្រូវបានរក្សាទុកទាំងស្រុងនៅក្នុងថតឯកសារដែលវាត្រូវបានពន្លា។ នេះអនុញ្ញាតឱ្យដាក់ឯកសារកម្មវិធីនៅលើ USB drive ឬស្រដៀងគ្នា ហើយដំណើរការវានៅលើម៉ាស៊ីនផ្សេងៗគ្នាដោយមិនចាំបាច់ឆ្លងកាត់ដំណើរការដំឡើង។

បច្ចុប្បន្ន :ref:`របៀប self-contained របស់កម្មវិធីកែសម្រួល Godot <doc_data_paths_self_contained_mode>` មិនអាចប្រើនៅក្នុងគម្រោងបានទេ។ ទោះជាយ៉ាងណាក៏ដោយ អ្នកនៅតែអាចជ្រើសរើសរក្សាទុកឯកសារកំណត់រចនាសម្ព័ន្ធផ្ទាល់ខ្លួនរបស់អ្នកទៅក្នុងថតឯកសារដែលមានឯកសារប្រតិបត្តិការដូចខាងក្រោម៖

::

    var config_path = OS.get_executable_path().get_base_dir().path_join("config.ini")
    # Then use `config_path` to save/load configuration files using ConfigFile or similar.

អ្នកប្រហែលជាចង់ធ្វើឱ្យរបៀប portable ជាជម្រើស ព្រោះវាមិនតែងតែចង់បាននោះទេ។
ជាធម្មតា នេះត្រូវបានអនុវត្តដោយរកមើលវត្តមានរបស់ឯកសារជាក់លាក់មួយនៅក្នុងថតឯកសាររបស់ឯកសារប្រតិបត្តិការ (ឧ. ឯកសារដែលមានឈ្មោះ ``portable.txt``) ហើយប្រើថតឯកសាររបស់ឯកសារប្រតិបត្តិការសម្រាប់ការកំណត់រចនាសម្ព័ន្ធតែនៅពេលដែលឯកសារនោះមានវត្តមានប៉ុណ្ណោះ។

.. warning::

    សូមចងចាំថានេះនឹងដំណើរការតែនៅពេលដែលកម្មវិធីត្រូវបានពន្លាទៅកាន់ទីតាំងដែលអាចសរសេរបាន (writable location) ប៉ុណ្ណោះ។ វានឹងបណ្តាលឱ្យមានកំហុសសិទ្ធិអនុញ្ញាត (permission errors) ប្រសិនបើឯកសារប្រតិបត្តិការត្រូវបានដំណើរការពីទីតាំងដែលអាចអានបានតែប៉ុណ្ណោះ ដូចជា ``C:\Program Files`` នៅលើ Windows។

ការបង្កើតកម្មវិធីដំឡើង (Installers)
-------------------------------------

ខណៈពេលដែលហ្គេមជាធម្មតាត្រូវបានដំឡើងតាមរយៈ launcher ដូចជា Steam ឬទាញយកជា ZIP កម្មវិធីជារឿយៗត្រូវបានចែកចាយជាកម្មវិធីដំឡើង (installers) សម្រាប់ការរួមបញ្ចូលកុំព្យូទ័រកាន់តែប្រសើរ។ កម្មវិធីដំឡើងអាចអនុវត្តសកម្មភាពដូចជាការបន្ថែមផ្លូវកាត់ទៅ Start Menu ឬ desktop ការដំឡើងការភ្ជាប់ឯកសារ (file associations) និងច្រើនទៀត។ កម្មវិធីដំឡើងក៏អាចត្រូវបានដំណើរការដោយស្វ័យប្រវត្តិតាមរយៈបន្ទាត់ពាក្យបញ្ជា ដែលធ្វើឱ្យពួកវាកាន់តែចង់បានសម្រាប់បរិយាកាសសាជីវកម្ម។

Godot មិនមានការគាំទ្រភ្ជាប់មកជាមួយសម្រាប់ការបង្កើតកម្មវិធីដំឡើងសម្រាប់គម្រោងដែលបាន export នោះទេ។
ទោះជាយ៉ាងណាក៏ដោយ វានៅតែអាចទៅរួចក្នុងការបង្កើតកម្មវិធីដំឡើងផ្ទាល់ខ្លួនរបស់អ្នកដោយប្រើឧបករណ៍ភាគីទីបី។

នេះគឺជាបញ្ជីមិនពេញលេញនៃឧបករណ៍ដែលអាចប្រើដើម្បីបង្កើតកម្មវិធីដំឡើង៖

- **Windows:** `Inno Setup <https://jrsoftware.org/isinfo.php>`__,
  `NSIS <https://nsis.sourceforge.io/Main_Page>`__

  - ប្រសិនបើអ្នកមានវិញ្ញាបនបត្រចុះហត្ថលេខាកូដ (code signing certificate) សូមចងចាំថាត្រូវចុះហត្ថលេខា *ទាំង* កម្មវិធីដំឡើង និងឯកសារប្រតិបត្តិការគម្រោង។ ដើម្បីធ្វើដូច្នេះ សូម :ref:`ចុះហត្ថលេខាឯកសារប្រតិបត្តិការគម្រោងដែលបាន export <doc_exporting_for_windows_code_signing>` បង្កើតកម្មវិធីដំឡើងដែលមានគម្រោងដែលបាន export បន្ទាប់មកចុះហត្ថលេខាដោយដៃលើកម្មវិធីដំឡើងដែលអ្នកទើបតែបានបង្កើត។

- **macOS:** `create-dmg <https://github.com/create-dmg/create-dmg>`__

- **Linux:** `Flatpak <https://docs.flatpak.org/en/latest/first-build.html>`__

  - មាន `Godot BaseApp <https://github.com/flathub/org.godotengine.Godot.BaseApp>`__ ដែលអាចប្រើជាមូលដ្ឋានសម្រាប់ការបង្កើតកញ្ចប់ Flatpak សម្រាប់គម្រោង Godot។
    សូមមើល `Pixelorama Flatpak <https://github.com/flathub/com.orama_interactive.Pixelorama>`__ សម្រាប់ឧទាហរណ៍នៃ Flatpak ដែលប្រើប្រាស់ BaseApp នេះ។

ធនធាន
------

ទំព័រទាំងនេះគ្របដណ្តប់លើកិច្ចការដែលអនុវត្តជាទូទៅនៅក្នុងកម្មវិធីមិនមែនហ្គេម៖

- :ref:`doc_runtime_loading_and_saving`
- :ref:`doc_http_request_class`
- :ref:`class_ConfigFile` (ប្រើសម្រាប់រក្សាទុកចំណូលចិត្តរបស់អ្នកប្រើប្រាស់)
