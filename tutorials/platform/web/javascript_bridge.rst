.. _doc_web_javascript_bridge:

Singleton របស់ JavaScriptBridge
===============================

នៅក្នុងកំណែបង្កើតគេហទំព័រ (web builds) singleton :ref:`JavaScriptBridge <class_JavaScriptBridge>`
អនុញ្ញាតឱ្យមានអន្តរកម្មជាមួយ JavaScript និងកម្មវិធីរុករកតាមអ៊ីនធឺណិត ហើយអាចត្រូវបានប្រើដើម្បីអនុវត្ត
មុខងារមួយចំនួនដែលមានតែលើគេហទំព័រប៉ុណ្ណោះ។

ការធ្វើអន្តរកម្មជាមួយ JavaScript
--------------------------------

ជួនកាល នៅពេលនាំចេញ Godot សម្រាប់គេហទំព័រ វាអាចចាំបាច់ត្រូវភ្ជាប់ទំនាក់ទំនង
ជាមួយកូដ JavaScript ខាងក្រៅ ដូចជា SDKs ភាគីទីបី បណ្ណាល័យ ឬ
គ្រាន់តែដើម្បីចូលប្រើមុខងារកម្មវិធីរុករកតាមអ៊ីនធឺណិតដែលមិនត្រូវបានបង្ហាញដោយផ្ទាល់ដោយ Godot។

singleton ``JavaScriptBridge`` ផ្តល់វិធីសាស្ត្រដើម្បីរុំវត្ថុ JavaScript ដើមទៅជា
:ref:`JavaScriptObject <class_JavaScriptObject>` របស់ Godot ដែលព្យាយាមផ្តល់អារម្មណ៍
ធម្មជាតិនៅក្នុងបរិបទនៃការសរសេរស្គ្រីប Godot (ឧ. GDScript និង C#)។

វិធីសាស្ត្រ :ref:`JavaScriptBridge.get_interface() <class_JavaScriptBridge_method_get_interface>`
ទាញយកវត្ថុមួយនៅក្នុងវិសាលភាពសកល (global scope)។

.. code-block:: gdscript

    extends Node

    func _ready():
        # Retrieve the `window.console` object.
        var console = JavaScriptBridge.get_interface("console")
        # Call the `window.console.log()` method.
        console.log("test")

:ref:`JavaScriptBridge.create_object() <class_JavaScriptBridge_method_create_object>`
បង្កើតវត្ថុថ្មីមួយតាមរយៈ constructor ``new`` របស់ JavaScript។

.. code-block:: gdscript

    extends Node

    func _ready():
        # Call the JavaScript `new` operator on the `window.Array` object.
        # Passing 10 as argument to the constructor:
        # JS: `new Array(10);`
        var arr = JavaScriptBridge.create_object("Array", 10)
        # Set the first element of the JavaScript array to the number 42.
        arr[0] = 42
        # Call the `pop` function on the JavaScript array.
        arr.pop()
        # Print the value of the `length` property of the array (9 after the pop).
        print(arr.length)

ដូចដែលអ្នកអាចឃើញ ដោយការរុំវត្ថុ JavaScript ទៅជា ``JavaScriptObject`` អ្នកអាច
ធ្វើអន្តរកម្មជាមួយពួកវាដូចជាពួកវាជាវត្ថុ Godot ដើម ដោយហៅវិធីសាស្ត្ររបស់ពួកវា
និងទាញយក (ឬសូម្បីតែកំណត់) លក្ខណៈសម្បត្តិ (properties) របស់ពួកវា។

ប្រភេទមូលដ្ឋាន (int, floats, strings, booleans) ត្រូវបានបម្លែងដោយស្វ័យប្រវត្តិ (floats
អាចបាត់បង់ភាពជាក់លាក់នៅពេលបម្លែងពី Godot ទៅ JavaScript)។ អ្វីៗផ្សេងទៀត
(ឧ. objects, arrays, functions) ត្រូវបានមើលឃើញជា ``JavaScriptObjects`` ដោយខ្លួនឯង។

Callbacks
---------

ការហៅកូដ JavaScript ពី Godot គឺល្អ ប៉ុន្តែជួនកាលអ្នកត្រូវហៅ
អនុគមន៍ Godot ពី JavaScript វិញ។

ករណីនេះស្មុគស្មាញជាងបន្តិច។ JavaScript ពឹងផ្អែកលើ garbage collection
ខណៈពេលដែល Godot ប្រើការរាប់ឯកសារយោង (reference counting) សម្រាប់ការគ្រប់គ្រងអង្គចងចាំ។ នេះមានន័យថាអ្នកត្រូវ
បង្កើត callbacks យ៉ាងច្បាស់លាស់ (ដែលត្រូវបានត្រឡប់ជា ``JavaScriptObjects``
ដោយខ្លួនឯង) ហើយអ្នកត្រូវរក្សាឯកសារយោងរបស់ពួកវា។

អាគុយម៉ង់ដែលបញ្ជូនដោយ JavaScript ទៅកាន់ callback នឹងត្រូវបានបញ្ជូនជា Godot ``Array`` តែមួយ។

.. code-block:: gdscript

    extends Node

    # Here we create a reference to the `_my_callback` function (below).
    # This reference will be kept until the node is freed.
    var _callback_ref = JavaScriptBridge.create_callback(_my_callback)

    func _ready():
        # Get the JavaScript `window` object.
        var window = JavaScriptBridge.get_interface("window")
        # Set the `window.onbeforeunload` DOM event listener.
        window.onbeforeunload = _callback_ref

    func _my_callback(args):
        # Get the first argument (the DOM event in our case).
        var js_event = args[0]
        # Call preventDefault and set the `returnValue` property of the DOM event.
        js_event.preventDefault()
        js_event.returnValue = ''

.. warning::

    វិធីសាស្ត្រ callback ដែលបង្កើតតាមរយៈ :ref:`JavaScriptBridge.get_interface() <class_JavaScriptBridge_method_get_interface>`
    (``_my_callback`` ក្នុងឧទាហរណ៍ខាងលើ) **ត្រូវតែ** ទទួលយកអាគុយម៉ង់ :ref:`Array<class_Array>` តែមួយគត់
    ដែលនឹងក្លាយជា `វត្ថុ arguments <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments>`__ របស់ JavaScript
    ដែលបានបម្លែងទៅជា array។ បើមិនដូច្នោះទេ វិធីសាស្ត្រ callback នឹងមិនត្រូវបានហៅឡើយ។

ខាងក្រោមនេះជាឧទាហរណ៍មួយទៀតដែលស្នើសុំអ្នកប្រើប្រាស់នូវ `ការអនុញ្ញាត Notification <https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API>`__
ហើយរង់ចាំដោយ asynchronous ដើម្បីផ្តល់ការជូនដំណឹង ប្រសិនបើការអនុញ្ញាតត្រូវបាន
ផ្តល់ឱ្យ៖

.. code-block:: gdscript

    extends Node

    # Here we create a reference to the `_on_permissions` function (below).
    # This reference will be kept until the node is freed.
    var _permission_callback = JavaScriptBridge.create_callback(_on_permissions)

    func _ready():
        # NOTE: This is done in `_ready` for simplicity, but SHOULD BE done in response
        # to user input instead (e.g. during `_input`, or `button_pressed` event, etc.),
        # otherwise it might not work.

        # Get the `window.Notification` JavaScript object.
        var notification = JavaScriptBridge.get_interface("Notification")
        # Call the `window.Notification.requestPermission` method which returns a JavaScript
        # Promise, and bind our callback to it.
        notification.requestPermission().then(_permission_callback)

    func _on_permissions(args):
        # The first argument of this callback is the string "granted" if the permission is granted.
        var permission = args[0]
        if permission == "granted":
            print("Permission granted, sending notification.")
            # Create the notification: `new Notification("Hi there!")`
            JavaScriptBridge.create_object("Notification", "Hi there!")
        else:
            print("No notification permission.")

តើខ្ញុំអាចប្រើបណ្ណាល័យដែលខ្ញុំចូលចិត្តបានទេ?
----------------------------------------------

អ្នកទំនងជាអាចប្រើបាន។ ដំបូង អ្នកត្រូវ
បញ្ចូលបណ្ណាល័យរបស់អ្នកនៅក្នុងទំព័រ។ អ្នកអាចប្ដូរ :ref:`Head Include <doc_javascript_export_options>` តាមបំណងក្នុងអំឡុងពេលនាំចេញ (សូមមើលខាងក្រោម)
ឬសូម្បីតែ :ref:`សរសេរគំរូផ្ទាល់ខ្លួនរបស់អ្នក <doc_customizing_html5_shell>`។

ក្នុងឧទាហរណ៍ខាងក្រោម យើងប្ដូរ ``Head Include`` តាមបំណងដើម្បីបន្ថែមបណ្ណាល័យខាងក្រៅ
(`axios <https://axios-http.com/>`__) ពីបណ្តាញចែកចាយខ្លឹមសារ (CDN) និងស្លាក
``<script>`` ទីពីរដើម្បីកំណត់អនុគមន៍ផ្ទាល់ខ្លួនរបស់យើង៖

.. code-block:: html

    <!-- Axios -->
    <script src="https://cdn.jsdelivr.net/npm/axios/dist/axios.min.js"></script>
    <!-- Custom function -->
    <script>
    function myFunc() {
        alert("My func!");
    }
    </script>

បន្ទាប់មកយើងអាចចូលប្រើទាំងបណ្ណាល័យ និងអនុគមន៍ពី Godot ដូចដែលយើងបានធ្វើនៅក្នុង
ឧទាហរណ៍មុនៗ៖

.. code-block:: gdscript

    extends Node

    # Here create a reference to the `_on_get` function (below).
    # This reference will be kept until the node is freed.
    var _callback = JavaScriptBridge.create_callback(_on_get)

    func _ready():
        # Get the `window` object, where globally defined functions are.
        var window = JavaScriptBridge.get_interface("window")
        # Call the JavaScript `myFunc` function defined in the custom HTML head.
        window.myFunc()
        # Get the `axios` library (loaded from a CDN in the custom HTML head).
        var axios = JavaScriptBridge.get_interface("axios")
        # Make a GET request to the current location, and receive the callback when done.
        axios.get(window.location.toString()).then(_callback)

    func _on_get(args):
        OS.alert("On Get")


ចំណុចប្រទាក់ eval
-----------------

វិធីសាស្ត្រ ``eval`` ដំណើរការស្រដៀងគ្នាទៅនឹងអនុគមន៍ JavaScript ដែលមានឈ្មោះដូចគ្នា។
វាទទួលយកខ្សែអក្សរជាអាគុយម៉ង់ ហើយប្រតិបត្តិវាជាកូដ JavaScript។
នេះអនុញ្ញាតឱ្យធ្វើអន្តរកម្មជាមួយកម្មវិធីរុករកតាមអ៊ីនធឺណិតតាមវិធីដែលមិនអាចធ្វើបានជាមួយភាសាស្គ្រីប
ដែលរួមបញ្ចូលក្នុង Godot។

.. tabs::
 .. code-tab:: gdscript

    func my_func():
        JavaScriptBridge.eval("alert('Calling JavaScript per GDScript!');")

 .. code-tab:: csharp

    private void MyFunc()
    {
        JavaScriptBridge.Eval("alert('Calling JavaScript per C#!');")
    }

តម្លៃនៃសេចក្តីថ្លែងការណ៍ JavaScript ចុងក្រោយត្រូវបានបម្លែងទៅជាតម្លៃ GDScript និង
ត្រឡប់ដោយ ``eval()`` ក្រោមកាលៈទេសៈជាក់លាក់៖

 * ``number`` របស់ JavaScript ត្រូវបានត្រឡប់ជា :ref:`class_float`
 * ``boolean`` របស់ JavaScript ត្រូវបានត្រឡប់ជា :ref:`class_bool`
 * ``string`` របស់ JavaScript ត្រូវបានត្រឡប់ជា :ref:`class_String`
 * ``ArrayBuffer``, ``TypedArray`` និង ``DataView`` របស់ JavaScript ត្រូវបានត្រឡប់ជា :ref:`PackedByteArray<class_PackedByteArray>`

.. tabs::
 .. code-tab:: gdscript

    func my_func2():
        var js_return = JavaScriptBridge.eval("var myNumber = 1; myNumber + 2;")
        print(js_return) # prints '3.0'

 .. code-tab:: csharp

    private void MyFunc2()
    {
        var jsReturn = JavaScriptBridge.Eval("var myNumber = 1; myNumber + 2;");
        GD.Print(jsReturn); // prints '3.0'
    }

តម្លៃ JavaScript ផ្សេងទៀតទាំងអស់ត្រូវបានត្រឡប់ជា ``null``។

គំរូនាំចេញ HTML5 អាចត្រូវបាន :ref:`បង្កើត <doc_compiling_for_web>` ដោយគ្មាន
ការគាំទ្រសម្រាប់ singleton ដើម្បីបង្កើនសុវត្ថិភាព។ ជាមួយនឹងគំរូបែបនេះ និងនៅលើ
ប្រព័ន្ធប្រតិបត្តិការក្រៅពី HTML5 ការហៅ ``JavaScriptBridge.eval`` ក៏នឹងត្រឡប់
``null`` ផងដែរ។ ភាពអាចប្រើបាននៃ singleton អាចត្រូវបានពិនិត្យជាមួយ
:ref:`feature tag <doc_feature_tags>` ``web``៖

.. tabs::
 .. code-tab:: gdscript

    func my_func3():
        if OS.has_feature('web'):
            JavaScriptBridge.eval("""
                console.log('The JavaScriptBridge singleton is available')
            """)
        else:
            print("The JavaScriptBridge singleton is NOT available")

 .. code-tab:: csharp

    private void MyFunc3()
    {
        if (OS.HasFeature("web"))
        {
            JavaScriptBridge.Eval("console.log('The JavaScriptBridge singleton is available')");
        }
        else
        {
            GD.Print("The JavaScriptBridge singleton is NOT available");
        }
    }

.. tip:: ខ្សែអក្សរច្រើនបន្ទាត់របស់ GDScript ដែលព័ទ្ធជុំវិញដោយសញ្ញាសម្រង់ 3 ``"""`` ដូចក្នុង
         ``my_func3()`` ខាងលើ គឺមានប្រយោជន៍ដើម្បីរក្សាកូដ JavaScript ឱ្យងាយស្រួលអាន។

វិធីសាស្ត្រ ``eval`` ក៏ទទួលយកអាគុយម៉ង់ Boolean ទីពីរជាជម្រើសផងដែរ ដែល
បញ្ជាក់ថាតើត្រូវប្រតិបត្តិកូដនៅក្នុងបរិបទប្រតិបត្តិសកល (global execution context) ឬអត់
ដោយលំនាំដើមគឺ ``false`` ដើម្បីការពារការបំពុល global namespace៖

.. tabs::
 .. code-tab:: gdscript

    func my_func4():
        # execute in global execution context,
        # thus adding a new JavaScript global variable `SomeGlobal`
        JavaScriptBridge.eval("var SomeGlobal = {};", true)

 .. code-tab:: csharp

    private void MyFunc4()
    {
        // execute in global execution context,
        // thus adding a new JavaScript global variable `SomeGlobal`
        JavaScriptBridge.Eval("var SomeGlobal = {};", true);
    }


.. _doc_web_downloading_files:

ការទាញយកឯកសារ
--------------

ការទាញយកឯកសារ (ឧ. ឯកសាររក្សាទុកហ្គេម) ពីការនាំចេញ Godot Web ទៅកាន់កុំព្យូទ័ររបស់អ្នកប្រើប្រាស់អាចធ្វើទៅបានដោយការធ្វើអន្តរកម្មដោយផ្ទាល់ជាមួយ JavaScript ប៉ុន្តែដោយសារវាជា
ករណីប្រើប្រាស់ទូទៅបំផុត Godot បង្ហាញមុខងារនេះទៅកាន់ការសរសេរស្គ្រីបតាមរយៈ
អនុគមន៍ :ref:`JavaScriptBridge.download_buffer() <class_JavaScriptBridge_method_download_buffer>`
ដែលអនុញ្ញាតឱ្យអ្នកទាញយក buffer ណាមួយដែលបានបង្កើត។

ខាងក្រោមនេះជាឧទាហរណ៍តិចតួចបំផុតអំពីរបៀបប្រើវា៖

extends Node

.. code-block:: gdscript

    func _ready():
        # Asks the user download a file called "hello.txt" whose content will be the string "Hello".
        JavaScriptBridge.download_buffer("Hello".to_utf8_buffer(), "hello.txt")

ហើយខាងក្រោមនេះជាឧទាហរណ៍ពេញលេញជាងមុនអំពីរបៀបទាញយកឯកសារដែលបានរក្សាទុកពីមុន៖

.. code-block:: gdscript

    extends Node

    # Open a file for reading and download it via the JavaScript singleton.
    func _download_file(path):
        var file = FileAccess.open(path, FileAccess.READ)
        if file == null:
            push_error("Failed to load file")
            return
        # Get the file name.
        var fname = path.get_file()
        # Read the whole file to memory.
        var buffer = file.get_buffer(file.get_len())
        # Prompt the user to download the file (will have the same name as the input file).
        JavaScriptBridge.download_buffer(buffer, fname)

    func _ready():
        # Create a temporary file.
        var config = ConfigFile.new()
        config.set_value("option", "one", false)
        config.save("/tmp/test.cfg")

        # Download it
        _download_file("/tmp/test.cfg")
