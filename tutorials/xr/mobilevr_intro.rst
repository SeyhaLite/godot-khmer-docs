.. _doc_mobilevr_intro:

Mobile VR
=========

Godot មានការអនុវត្ត mobile VR ដែលត្រូវបានបង្កើតឡើងសម្រាប់ប្រើជាមួយទូរស័ព្ទដែលដាក់នៅខាងក្នុងប្រអប់កាន់ VR។
វាត្រូវបានអនុវត្តតាមរយៈ :ref:`MobileVRInterface <class_mobilevrinterface>`។
នេះគឺជាការអនុវត្តមូលដ្ឋានបំផុតដែលបញ្ចេញរូបភាព stereoscopic ទន្ទឹមគ្នា។
វាគាំទ្រការតាមដាន 3DOF មូលដ្ឋាននៅលើទូរស័ព្ទដែលផ្តល់ទិន្នន័យ gyroscope និង accelerometer។

.. warning::

    ការអនុវត្តនេះមិនត្រូវបានថែទាំយ៉ាងសកម្មទេ។ ដោយសារវាអនុញ្ញាតឱ្យអ្នកថែទាំ និងអ្នកត្រួតពិនិត្យមានលទ្ធភាព
    សាកល្បងការបង្ហាញ stereoscopic ដោយមិនចាំបាច់មានផ្នែករឹង XR ថ្លៃៗ
    ចំណុចប្រទាក់ XR នេះត្រូវបានប្រើភាគច្រើនសម្រាប់គោលបំណងធ្វើរោគវិនិច្ឆ័យ។


.. tabs::
  .. code-tab:: gdscript GDScript

    extends Node3D

    var xr_interface: XRInterface

    func _ready() -> void:
        xr_interface = XRServer.find_interface("Native mobile")
        if xr_interface and xr_interface.initialize():
            print("Mobile VR initialized successfully")

            # Change our main viewport to output to the HMD.
            get_viewport().use_xr = true
        else:
            print("Mobile VR not initialized, please check if your headset is connected")

  .. code-tab:: csharp

    using Godot;

    public partial class MyNode3D : Node3D
    {
        private XRInterface _xrInterface;

        public override void _Ready()
        {
            _xrInterface = XRServer.FindInterface("Native mobile");
            if(_xrInterface != null && _xrInterface.Initialize())
            {
                GD.Print("Mobile VR initialized successfully");

                // Change our main viewport to output to the HMD.
                GetViewport().UseXR = true;
            }
            else
            {
                GD.Print("Mobile VR not initialized, please check if your headset is connected");
            }
        }
    }

ចំណុចប្រទាក់ mobile VR មានការកំណត់ផ្សេងៗដែលគ្រប់គ្រងលទ្ធផលដែលបង្ហាញលើអេក្រង់។
ការកំណត់សំខាន់បំផុតពីរគឺថេរ ``k1`` និង ``k2`` ដែលប៉ះពាល់ដល់កម្រិតនៃការបង្ខូចទ្រង់ទ្រាយរាងធុង (barrel distortion)
ដែលត្រូវបានអនុវត្តដើម្បីទប់ទល់នឹងការបង្ខូចទ្រង់ទ្រាយកែវលែននៃប្រអប់កាន់ទូរស័ព្ទ VR ដែលបានប្រើ។
ឧបករណ៍ជាច្រើនមានលេខកូដ QR ដែលអ្នកអាចស្កេនដើម្បីទទួលបានព័ត៌មាននេះ។

វាក៏សំខាន់ផងដែរក្នុងការផ្តល់វិមាត្រត្រឹមត្រូវនៃឧបករណ៍ និងអេក្រង់ទូរស័ព្ទ ដោយរង្វាស់ទាំងនេះត្រូវបានរក្សាទុកជាសង់ទីម៉ែត្រ។
