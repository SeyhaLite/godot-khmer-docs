.. _doc_webxr_intro:

WebXR
=====

WebXR គឺជាស្តង់ដារគេហទំព័រសម្រាប់ផ្តល់បទពិសោធន៍ XR ដោយផ្ទាល់ពីកម្មវិធីរុករកតាមអ៊ីនធឺណិត (web browser)
ដោយអ្នកប្រើប្រាស់មិនចាំបាច់ដំឡើងអ្វីទាំងអស់។ Godot មានការគាំទ្រ WebXR ភ្ជាប់មកជាមួយស្រាប់។

.. note::

    ដោយសារវាប្រើប្រាស់ការនាំចេញ HTML WebXR តម្រូវឱ្យប្រើ compatibility renderer។
    បច្ចុប្បន្ន Godot តម្រូវឱ្យមានការគាំទ្រ multiview សម្រាប់ stereo rendering ដែលមិនមាននៅលើឧបករណ៍ដែលអាចប្រើ WebXR ទាំងអស់នោះទេ។

ការរៀបចំ
--------

ការរៀបចំ WebXR មានភាពខុសគ្នាបន្តិចបន្តួច ព្រោះកម្មវិធីរបស់អ្នកតែងតែចាប់ផ្តើមជាទំព័រគេហទំព័រធម្មតាដែលមិនមែនជា XR។
ដូច្នេះយើងកំណត់ 2D UI នៅលើទំព័រចម្បងរបស់យើងដែលរួមបញ្ចូលប៊ូតុងមួយសម្រាប់ប្តូរទៅ XR។

យើងនឹងត្រូវការកូដខាងក្រោមដើម្បីឱ្យអ្វីៗដំណើរការ៖

.. tabs::
  .. code-tab:: gdscript GDScript

    extends Node3D

    @onready var start_xr_button: Button = $EnterWebXR

    # Our WebXR interface.
    var xr_interface: WebXRInterface

    # Is a WebXR is_session_supported query running
    var webxr_session_query: bool = false

    # Set this to true if we wish to have an AR session
    var require_ar: bool = false

    # Set this to true if we wish to have hand tracking
    var enable_hand_tracking: bool = false

    # Handle the Enter VR button on the WebXR browser
    func _on_enter_webxr_button_pressed() -> void:
        # Configure the WebXR interface
        xr_interface.session_mode = "immersive-ar" if require_ar else "immersive-vr"
        xr_interface.requested_reference_space_types = "local-floor, local"
        xr_interface.required_features = "local-floor"
        xr_interface.optional_features = ""

        # Add hand-tracking if needed
        if enable_hand_tracking:
            xr_interface.optional_features += ", hand-tracking"

        # Initialize the interface. This should trigger either _on_webxr_session_started
        # or _on_webxr_session_failed
        if not xr_interface.initialize():
            OS.alert("Failed to initialize WebXR")


    # Called when we're ready
    func _ready() -> void:
        xr_interface = XRServer.find_interface("WebXR")
        if xr_interface:
            # Connect our signals
            xr_interface.session_supported.connect(_on_webxr_session_supported)
            xr_interface.session_started.connect(_on_webxr_session_started)
            xr_interface.session_ended.connect(_on_webxr_session_ended)
            xr_interface.session_failed.connect(_on_webxr_session_failed)

           	webxr_session_query = true
        	xr_interface.is_session_supported("immersive-ar" if require_ar else "immersive-vr")
        else:
            print("WebXR is not available")


    # Handle WebXR session supported check
    func _on_webxr_session_supported(session_mode: String, supported: bool) -> void:
        # Skip if not running session-query
        if not webxr_session_query:
            return

        # Clear the query flag
        webxr_session_query = false

        # Report if not supported
        if not supported:
            OS.alert("Your web browser doesn't support " + session_mode + ". Sorry!")
            return

        # WebXR supported - show canvas on web browser to enter WebVR
        start_xr_button.visible = true


    # Called when the WebXR session has started successfully
    func _on_webxr_session_started() -> void:
        # Hide the canvas and switch the viewport to XR
        start_xr_button.visible = false

        get_viewport().transparent_bg = require_ar
        get_viewport().use_xr = true


    # Called when the user ends the immersive VR session
    func _on_webxr_session_ended() -> void:
        # Show the canvas and switch the viewport to non-XR
        start_xr_button.visible = true

        get_viewport().transparent_bg = false
        get_viewport().use_xr = false


    # Called when the immersive VR session fails to start
    func _on_webxr_session_failed(message: String) -> void:
        OS.alert("Unable to enter VR: " + message)
        start_xr_button.visible = true


សូមប្រាកដថា signal ``button_pressed`` របស់ប៊ូតុង "Enable WebXR" ហៅវិធីសាស្ត្រ ``_on_enter_webxr_button_pressed``។

.. note::

    នៅក្នុងកូដខាងលើ យើងព្យាយាមប្រើ reference space ``local-floor``។
    Reference space នេះសន្មតថាការលេងហ្គេមត្រូវការដឹងពីកម្ពស់របស់អ្នកលេងពីកម្រាល។

    សម្រាប់ហ្គេមដែលអ្នកលេងអង្គុយនៅខាងក្នុងយានយន្ត ដូចជាហ្គេមក្លែងធ្វើការហោះហើរ ឬហ្គេមប្រណាំងឡាន reference space ``local`` អាចសមស្របជាង។


ការបញ្ចូលឧបករណ៍បញ្ជា (Controller input)
------------------------------------------

ប្រព័ន្ធបញ្ចូលនៅក្នុង WebXR ដំណើរការជាមួយសំណុំនៃការបញ្ចូលថេរដែលលាក់បាំងផ្នែករឹងពិតប្រាកដដែលកំពុងប្រើប្រាស់។ ដើម្បីអនុញ្ញាតឱ្យកូដអាចប្រើបានទាំងនៅក្នុងកម្មវិធី WebXR និង OpenXR ការបញ្ចូលទាំងនេះត្រូវបានផ្គូផ្គងទៅនឹងសកម្មភាពដែលត្រួតស៊ីគ្នាជាមួយ action map លំនាំដើមដែលប្រើដោយចំណុចប្រទាក់ OpenXR របស់យើង។

មានភាពខុសគ្នាតិចតួច ដូចជា WebXR បំបែក touchpad និង thumbsticks ជាការបញ្ចូលដាច់ដោយឡែកពីគ្នា ជំនួសឱ្យការរៀបចំការបញ្ចូលចម្បង និងបន្ទាប់បន្សំដែលមាននៅក្នុង OpenXR action map លំនាំដើមរបស់យើង។

ការបញ្ចូលស្នូលខាងក្រោមអាចប្រើបានសម្រាប់ WebXR៖


.. table::
   :widths: auto

   +------------------+---------+-------------------------------------------+
   | ឈ្មោះ            | ប្រភេទ  | ការពិពណ៌នា                                |
   +------------------+---------+-------------------------------------------+
   | trigger_click    | Boolean | ``true`` ប្រសិនបើ trigger ត្រូវបានចុច     |
   +------------------+---------+-------------------------------------------+
   | trigger          | Float   | តម្លៃ trigger ចន្លោះពី 0.0 និង 1.0        |
   +------------------+---------+-------------------------------------------+
   | grip_click       | Boolean | ``true`` ប្រសិនបើប៊ូតុង grip ត្រូវបានចុច  |
   +------------------+---------+-------------------------------------------+
   | grip             | Float   | តម្លៃ grip ចន្លោះពី 0.0 និង 1.0           |
   +------------------+---------+-------------------------------------------+
   | touchpad_click   | Boolean | ``true`` ប្រសិនបើ touchpad ត្រូវបានចុច    |
   +------------------+---------+-------------------------------------------+
   | thumbstick_click | Boolean | ``true`` ប្រសិនបើ thumbstick ត្រូវបានចុច  |
   +------------------+---------+-------------------------------------------+
   | ax_button        | Boolean | ``true`` ប្រសិនបើប៊ូតុង A ឬ X ត្រូវបានចុច |
   +------------------+---------+-------------------------------------------+
   | by_button        | Boolean | ``true`` ប្រសិនបើប៊ូតុង B ឬ Y ត្រូវបានចុច |
   +------------------+---------+-------------------------------------------+
   | touchpad_x       | Float   | ចលនាម្រាមដៃនៅលើ touchpad ក្នុងទិសដៅ X     |
   +------------------+---------+-------------------------------------------+
   | touchpad_y       | Float   | ចលនាម្រាមដៃនៅលើ touchpad ក្នុងទិសដៅ Y     |
   +------------------+---------+-------------------------------------------+
   | touchpad         | Vector2 | ការបញ្ចូល touchpad ជា Vector2             |
   +------------------+---------+-------------------------------------------+
   | thumbstick_x     | Float   | ចលនា thumbstick ក្នុងទិសដៅ X              |
   +------------------+---------+-------------------------------------------+
   | thumbstick_y     | Float   | ចលនា thumbstick ក្នុងទិសដៅ Y              |
   +------------------+---------+-------------------------------------------+
   | thumbstick       | Vector2 | ការបញ្ចូល thumbstick ជា Vector2           |
   +------------------+---------+-------------------------------------------+

WebXR ក៏បង្ហាញ ``aim`` និង ``grip`` poses ដែលកំណត់ទីតាំងបែរទៅមុខនៅចុងឧបករណ៍បញ្ជា និងទីតាំងនៅលើកន្លែងកាន់ឧបករណ៍បញ្ជារៀងៗខ្លួន។
