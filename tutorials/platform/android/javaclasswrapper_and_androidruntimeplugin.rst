.. _doc_javaclasswrapper_and_androidruntimeplugin:

ការរួមបញ្ចូលជាមួយ Android APIs
==============================

ប្រព័ន្ធប្រតិបត្តិការ Android មាន APIs ជាច្រើន ក៏ដូចជាប្រព័ន្ធអេកូឡូស៊ីដ៏សម្បូរបែបនៃបណ្ណាល័យភាគីទីបីដែលមានមុខងារទូលំទូលាយ និង
ចម្រុះ ដូចជាការជូនដំណឹងរុញ (push notifications) ការវិភាគ (analytics) ការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវ ការផ្សាយពាណិជ្ជកម្ម ជាដើម...

មុខងារទាំងនេះមិនសមហេតុផលក្នុងការដាក់បញ្ចូលក្នុងស្នូលរបស់ Godot ខ្លួនឯងទេ ដូច្នេះ Godot បានផ្តល់ជូននូវ :ref:`ប្រព័ន្ធកម្មវិធីជំនួយ Android <doc_android_plugin>` ជាយូរមកហើយ។
:ref:`ប្រព័ន្ធកម្មវិធីជំនួយ Android <doc_android_plugin>` អនុញ្ញាតឱ្យអ្នកអភិវឌ្ឍន៍បង្កើតកម្មវិធីជំនួយ Godot Android ដោយប្រើកូដ Java ឬ Kotlin
ដែលផ្តល់នូវចំណុចប្រទាក់ដើម្បីចូលប្រើ និងប្រើប្រាស់ Android APIs ឬបណ្ណាល័យភាគីទីបីនៅក្នុងគម្រោង Godot ពី GDScript, C# ឬ GDExtension។

.. code-block:: kotlin

    class MyAndroidSingleton(godot: Godot?) : GodotPlugin(godot) {
	    @UsedByGodot
	    fun doSomething(value: String) {
		    // ...
	    }
    }


ទោះជាយ៉ាងណាក៏ដោយ ការសរសេរកម្មវិធីជំនួយ Android ទាមទារចំណេះដឹងអំពីកូដ Java ឬ Kotlin ដែលអ្នកអភិវឌ្ឍន៍ Godot ភាគច្រើនមិនមាន។
ដូច្នេះហើយ មាន Android APIs និងបណ្ណាល័យភាគីទីបីជាច្រើនដែលមិនមានកម្មវិធីជំនួយ Godot ដែលអ្នកអភិវឌ្ឍន៍អាចភ្ជាប់ទំនាក់ទំនងជាមួយបាន។
តាមពិត នេះគឺជាមូលហេតុចម្បងមួយដែលអ្នកអភិវឌ្ឍន៍លើកឡើងថា មិនអាចប្តូរមកប្រើ Godot ពីម៉ាស៊ីនហ្គេមផ្សេងទៀតបាន។

ដើម្បីដោះស្រាយបញ្ហានេះ យើងបានណែនាំឧបករណ៍មួយចំនួននៅក្នុង **Godot 4.4** ដើម្បីសម្រួលដល់ដំណើរការសម្រាប់អ្នកអភិវឌ្ឍន៍ក្នុងការចូលប្រើ Android APIs និងបណ្ណាល័យភាគីទីបី។

JavaClassWrapper (Godot singleton)
----------------------------------

``JavaClassWrapper`` គឺជា :ref:`Godot singleton <class_JavaClassWrapper>` ដែលអនុញ្ញាតឱ្យ
បង្កើត instances នៃថ្នាក់ (classes) Java / Kotlin, អនុវត្តចំណុចប្រទាក់ (interfaces) Java / Kotlin និងហៅវិធីសាស្ត្រ (methods) លើពួកវាដោយប្រើតែ GDScript, C# ឬ GDExtension។

.. code-block:: gdscript

    var LocalDateTime = JavaClassWrapper.wrap("java.time.LocalDateTime")
    var DateTimeFormatter = JavaClassWrapper.wrap("java.time.format.DateTimeFormatter")

    var datetime = LocalDateTime.now()
    var formatter = DateTimeFormatter.ofPattern("dd-MM-yyyy HH:mm:ss")

    print(datetime.format(formatter))

នៅក្នុងកូដខាងលើ ``JavaClassWrapper`` ត្រូវបានប្រើពី GDScript ដើម្បីចូលប្រើថ្នាក់ Java ``LocalDateTime`` និង ``DateTimeFormatter``។
តាមរយៈ ``JavaClassWrapper`` យើងអាចហៅវិធីសាស្ត្ររបស់ថ្នាក់ Java ដោយផ្ទាល់ពី GDScript ហាក់ដូចជាពួកវាជាវិធីសាស្ត្រ GDScript។

.. code-block:: gdscript

    class PrintProxy:
        func println(content: String) -> void:
            print(content)

    var print_proxy = PrintProxy.new()
    var printer_object = JavaClassWrapper.create_proxy(print_proxy, ["android.util.Printer"])
    printer_object.println("Hello Godot World!")

នៅក្នុងកូដខាងលើ ``JavaClassWrapper`` ត្រូវបានប្រើដើម្បីអនុវត្តចំណុចប្រទាក់ Java ``android.util.Printer`` ពី GDScript ដោយប្រើ :ref:`Object<class_Object>` ជាការអនុវត្ត។
proxy ដែលបានបង្កើត instance អាចត្រូវបានបញ្ជូនទៅវិធីសាស្ត្រ Java ដែលទទួលយកប៉ារ៉ាម៉ែត្រ ``android.util.Printer``។

សូមពិនិត្យមើល :ref:`ឯកសារ JavaClassWrapper <class_JavaClassWrapper>` ដើម្បីស្វែងយល់បន្ថែមអំពី API របស់វា។

កម្មវិធីជំនួយ AndroidRuntime
-----------------------------

``JavaClassWrapper`` គឺអស្ចារ្យណាស់ ប៉ុន្តែដើម្បីធ្វើរឿងជាច្រើននៅលើ Android អ្នកត្រូវការសិទ្ធិចូលប្រើវត្ថុវដ្តជីវិត / ពេលដំណើរការ (lifecycle / runtime objects) ផ្សេងៗរបស់ Android។
កម្មវិធីជំនួយ ``AndroidRuntime`` គឺជា `កម្មវិធីជំនួយ Godot Android ដែលភ្ជាប់មកជាមួយស្រាប់ <https://javadoc.io/doc/org.godotengine/godot/latest/org/godotengine/godot/plugin/AndroidRuntimePlugin.html>`_ ដែលអនុញ្ញាតឱ្យអ្នកធ្វើដូច្នេះបាន។

ការរួមបញ្ចូលគ្នារវាង ``JavaClassWrapper`` និងកម្មវិធីជំនួយ ``AndroidRuntime`` អនុញ្ញាតឱ្យអ្នកអភិវឌ្ឍន៍ចូលប្រើ និងប្រើប្រាស់ Android APIs ដោយមិនចាំបាច់ប្តូរចេញពី GDScript ឬប្រើឧបករណ៍ណាមួយក្រៅពី Godot ខ្លួនឯងឡើយ។
នេះគឺជាជំហាន **ដ៏ធំ** សម្រាប់ការទទួលយក Godot សម្រាប់ការអភិវឌ្ឍ Android៖

- ប្រសិនបើអ្នកត្រូវការធ្វើអ្វីមួយដែលសាមញ្ញ ឬប្រើប្រាស់តែផ្នែកតូចមួយនៃបណ្ណាល័យភាគីទីបី អ្នកមិនចាំបាច់បង្កើតកម្មវិធីជំនួយទេ
- វាអនុញ្ញាតឱ្យអ្នកអភិវឌ្ឍន៍រួមបញ្ចូលមុខងារ Android បានយ៉ាងឆាប់រហ័ស
- វាអនុញ្ញាតឱ្យអ្នកអភិវឌ្ឍន៍បង្កើត Godot addons ដោយប្រើតែ GDScript និង ``JavaClassWrapper`` (មិនត្រូវការ Java ឬ Kotlin ទេ)

.. note::

    សម្រាប់ការនាំចេញដោយប្រើ ``gradle`` Godot នឹងបញ្ចូលឯកសារ ``.jar`` ឬ ``.aar`` ដែលវារកឃើញនៅក្នុងថត ``addons`` នៃគម្រោងដោយស្វ័យប្រវត្តិ។
    ដូច្នេះដើម្បីប្រើបណ្ណាល័យភាគីទីបី អ្នកគ្រាន់តែទម្លាក់ឯកសារ ``.jar`` ឬ ``.aar`` របស់វានៅក្នុងថត ``addons`` ហើយហៅវិធីសាស្ត្ររបស់វាដោយផ្ទាល់ពី GDScript ដោយប្រើ ``JavaClassWrapper``។

ឧទាហរណ៍៖ បង្ហាញ Android toast
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: gdscript

    # Retrieve the AndroidRuntime singleton.
    var android_runtime = Engine.get_singleton("AndroidRuntime")
    if android_runtime:
        # Retrieve the Android Activity instance.
        var activity = android_runtime.getActivity()

        # Create a Godot Callable to wrap the toast display logic.
        var toast_callable = func():
            # Use JavaClassWrapper to retrieve the android.widget.Toast class, then make and show a toast using the class APIs.
            var ToastClass = JavaClassWrapper.wrap("android.widget.Toast")
            ToastClass.makeText(activity, "This is a test", ToastClass.LENGTH_LONG).show()

        # Wrap the Callable in a Java Runnable and run it on the Android UI thread to show the toast.
        activity.runOnUiThread(android_runtime.createRunnableFromGodotCallable(toast_callable))

ឧទាហរណ៍៖ ញ័រឧបករណ៍ (Vibrate the device)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: gdscript

    # Retrieve the AndroidRuntime singleton.
    var android_runtime = Engine.get_singleton("AndroidRuntime")
    if android_runtime:
        # Retrieve the Android Vibrator system service and check if the device supports it.
        var vibrator_service = android_runtime.getApplicationContext().getSystemService("vibrator")
        if vibrator_service and vibrator_service.hasVibrator():
            # Configure and run a VibrationEffect.
            var VibrationEffect = JavaClassWrapper.wrap("android.os.VibrationEffect")
            var effect = VibrationEffect.createOneShot(500, VibrationEffect.DEFAULT_AMPLITUDE)
            vibrator_service.vibrate(effect)

ឧទាហរណ៍៖ ការចូលប្រើថ្នាក់ខាងក្នុង (Inner classes)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ថ្នាក់ខាងក្នុង Java អាចត្រូវបានចូលប្រើដោយប្រើសញ្ញា ``$``៖

.. code-block:: gdscript

    # Accessing 'VERSION' class, which is an inner class from the 'android.os.Build' class.
    var version = JavaClassWrapper.wrap("android.os.Build$VERSION")
    var sdk_int = version.SDK_INT
    if sdk_int == 30:
        # Do something specific on android 11 devices.
    else:
        # All other devices

ឧទាហរណ៍៖ ការហៅ Constructor
~~~~~~~~~~~~~~~~~~~~~~~~~~

Constructor ត្រូវបានហៅដោយការហៅវិធីសាស្ត្រដែលមានឈ្មោះដូចគ្នានឹងថ្នាក់។

ឧទាហរណ៍នេះបង្កើត intent ដើម្បីផ្ញើអត្ថបទ៖

.. code-block:: gdscript

    # Retrieve the AndroidRuntime singleton.
    var android_runtime = Engine.get_singleton("AndroidRuntime")
    if android_runtime:
        var Intent = JavaClassWrapper.wrap("android.content.Intent")
        var activity = android_runtime.getActivity()
        var intent = Intent.Intent() # Call the constructor.
        intent.setAction(Intent.ACTION_SEND)
        intent.putExtra(Intent.EXTRA_TEXT, "This is a test message.")
        intent.setType("text/plain")
        activity.startActivity(intent)

ឧទាហរណ៍៖ ការរក្សាទុករូបភាពទៅក្នុងវិចិត្រសាល Android
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: gdscript

    # Retrieve the AndroidRuntime singleton.
    var android_runtime = Engine.get_singleton("AndroidRuntime")
    if android_runtime:
        var Intent = JavaClassWrapper.wrap("android.content.Intent")
        var activity = android_runtime.getActivity()
        var intent = Intent.Intent()

        # Create the File and Uri.
        var Uri = JavaClassWrapper.wrap("android.net.Uri")
        var File = JavaClassWrapper.wrap("java.io.File")
        var file = File.File(file_path_to_image_here)
        var uri = Uri.fromFile(file)

        # Set Action and Data of Intent.
        intent.setAction(Intent.ACTION_MEDIA_SCANNER_SCAN_FILE)
        intent.setData(uri)

        # Broadcast it.
        activity.sendBroadcast(intent)
